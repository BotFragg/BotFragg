"""Persistence and orchestration for alerts."""

from __future__ import annotations

import asyncio
import logging
from collections import defaultdict
from collections.abc import Awaitable, Callable, Iterator
from dataclasses import dataclass
from datetime import UTC, datetime
from functools import partial
from typing import cast
from uuid import UUID

from tortoise.transactions import in_transaction

from ..database import TRANSIENT_DATABASE_ERRORS
from ..models import (
    Account,
    Alert,
    AlertNotification,
    User,
)
from ..monitoring import account_label
from .accounts import (
    daily_shop_user_ids,
    resolve_account,
    selected_account,
)
from .auth import AuthenticationRequiredError
from .http import RateLimitedError
from .shop import Offer, ShopData, ShopService, ShopUnavailableError


log = logging.getLogger(__name__)
MAX_ALERTS_PER_PAGE = 20
ALL_ACCOUNTS = "all"
# A long Riot cooldown is reported as a failure instead of stalling the daily run.
MAX_RATE_LIMIT_WAIT_SECONDS = 120
# asyncpg rejects more than 32,767 bind arguments in one statement.
BULK_QUERY_SIZE = 1000


def _batched[T](values: list[T]) -> Iterator[list[T]]:
    """Split IDs so a single query cannot exceed the bind-argument limit."""
    for start in range(0, len(values), BULK_QUERY_SIZE):
        yield values[start : start + BULK_QUERY_SIZE]


def _final_price(offer: Offer) -> int:
    """Return the price a purchase actually charges."""
    return offer.discount_price if offer.discount_price is not None else offer.price


def _alert_offers(
    storefront: ShopData, *, include_night_market: bool
) -> dict[str, Offer]:
    """Return the cheapest offer per skin across the daily shop and Night Market."""
    offers: dict[str, Offer] = {}
    if include_night_market and storefront.night_market_expires is not None:
        for offer in storefront.night_market:
            offers[offer.skin.uuid] = offer
    for offer in storefront.offers:
        current = offers.get(offer.skin.uuid)
        # A missing catalog price parses as zero; never let it displace a discount.
        if current is None or (
            offer.price > 0 and _final_price(offer) < _final_price(current)
        ):
            offers[offer.skin.uuid] = offer
    return offers


@dataclass(slots=True)
class AlertPage:
    """Hold one bounded page of alerts and its normalized pagination metadata."""

    alerts: list[Alert]
    total: int
    page: int
    pages: int
    page_size: int
    start: int = 1


async def create_alert(
    user_id: int, account: Account, skin_uuid: UUID
) -> tuple[Alert, bool]:
    """Create an account-scoped skin alert or return the existing duplicate."""
    if account.user_id != user_id:
        raise ValueError("Account does not belong to this Discord user")
    async with in_transaction() as connection:
        current = (
            await account.persisted_row()
            .using_db(connection)
            .select_for_update()
            .get_or_none()
        )
        if current is None:
            raise ValueError("Account no longer exists")
        return await Alert.get_or_create(
            account=current, skin_uuid=skin_uuid, using_db=connection
        )


async def create_skin_alerts(
    user: User, skin_uuid: UUID, account: str | None
) -> list[Alert]:
    """Create missing alerts on the requested accounts without switching accounts."""
    if account is not None:
        account = account.strip()
        if not account:
            raise ValueError("Empty account selection")
    all_accounts = (
        user.alert_all_accounts
        if account is None
        else account.casefold() == ALL_ACCOUNTS
    )
    if not all_accounts:
        target = (
            await selected_account(user.id, user=user)
            if account is None
            else await resolve_account(user.id, account)
        )
        if target is None or not await User.exists(
            id=user.id, created_at=user.created_at
        ):
            raise ValueError("Account not found")
        alert, created = await create_alert(user.id, target, skin_uuid)
        return [alert] if created else []

    # Lock in a consistent order so concurrent requests agree on missing alerts.
    async with in_transaction():
        accounts = await (
            Account.filter(user_id=user.id, user__created_at=user.created_at)
            .order_by("created_at", "puuid")
            .select_for_update(of=("account",))
        )
        if not accounts:
            raise ValueError("No linked accounts")
        existing = set(
            await Alert.filter(
                account_id__in=[target.puuid for target in accounts],
                skin_uuid=skin_uuid,
            ).values_list("account_id", flat=True)
        )
        return [
            await Alert.create(account=target, skin_uuid=skin_uuid)
            for target in accounts
            if target.puuid not in existing
        ]


async def _alert_boundary_page(
    user_id: int,
    anchor_id: int,
    page_size: int,
    *,
    forward: bool,
    inclusive: bool = False,
) -> list[Alert]:
    """Return the page that starts at, after, or before one alert ID."""
    if forward:
        boundary = {"id__gte": anchor_id} if inclusive else {"id__gt": anchor_id}
        return await (
            Alert.filter(account__user_id=user_id, **boundary)
            .select_related("account")
            .order_by("id")
            .limit(page_size)
        )
    rows = await (
        Alert.filter(account__user_id=user_id, id__lt=anchor_id)
        .select_related("account")
        .order_by("-id")
        .limit(page_size)
    )
    return list(reversed(rows))


async def list_alerts_page(
    user_id: int,
    page: int,
    page_size: int,
    *,
    anchor_id: int | None = None,
    forward: bool = True,
    inclusive: bool = False,
) -> AlertPage:
    """Fetch an owner-scoped alert page, wrapping page indexes and bounding size.

    When ``anchor_id`` is given the page is anchored to that alert instead of a row
    offset, so an alert removed from another view cannot shift the page and skip a
    row. ``forward`` selects the page after or before the anchor; paging past either
    end wraps around. ``inclusive`` keeps the anchor itself, which re-renders the
    same window after one of its rows is removed.
    """
    page_size = max(1, min(page_size, MAX_ALERTS_PER_PAGE))
    rows = Alert.filter(account__user_id=user_id).select_related("account")
    total = await rows.count()
    if not total:
        return AlertPage([], 0, 0, 0, page_size)
    pages = (total + page_size - 1) // page_size

    if anchor_id is None:
        page %= pages
        start = page * page_size + 1
        alerts = await rows.order_by("id").offset(page * page_size).limit(page_size)
    else:
        alerts = await _alert_boundary_page(
            user_id, anchor_id, page_size, forward=forward, inclusive=inclusive
        )
        if alerts:
            start = (
                await Alert.filter(
                    account__user_id=user_id, id__lt=alerts[0].id
                ).count()
                + 1
            )
            page = (start - 1) // page_size
        else:
            page = 0 if forward else pages - 1
            start = page * page_size + 1
            alerts = await rows.order_by("id").offset(page * page_size).limit(page_size)
    if not alerts:
        total = await rows.count()
        if not total:
            return AlertPage([], 0, 0, 0, page_size)
        pages = (total + page_size - 1) // page_size
        page %= pages
        start = page * page_size + 1
        alerts = await rows.order_by("id").offset(page * page_size).limit(page_size)

    return AlertPage(alerts, total, page, pages, page_size, start)


async def remove_alert(user_id: int, alert_id: int) -> Alert | None:
    """Delete and return an alert only when it belongs to the requesting user."""
    alert = (
        await Alert.filter(id=alert_id, account__user_id=user_id)
        .select_related("account")
        .get_or_none()
    )
    if alert:
        await alert.delete()
    return alert


async def first_alert(user_id: int) -> Alert | None:
    """Return a user's first alert with its linked account loaded."""
    return (
        await Alert.filter(account__user_id=user_id).prefetch_related("account").first()
    )


async def user_ids_with_alerts() -> set[int]:
    """Return distinct Discord IDs that own at least one alert."""
    # Tortoise's annotation describes tuples even when flat=True returns scalars.
    ids = cast(
        "list[int]",
        await Alert.all().distinct().values_list("account__user_id", flat=True),
    )
    return set(ids)


async def accounts_for_users(user_ids: list[int]) -> list[Account]:
    """Return accounts eligible for daily checks in creation order for one user batch."""
    return await (
        Account.filter(user_id__in=user_ids, expiry_notice_sent=False)
        .select_related("user")
        .order_by("created_at")
    )


async def account_ids_with_alerts(account_ids: list[str]) -> set[str]:
    """Return only the supplied account IDs that currently have alerts."""
    found: set[str] = set()
    for batch in _batched(account_ids):
        found.update(
            cast(
                "list[str]",
                await Alert.filter(account_id__in=batch).values_list(
                    "account_id", flat=True
                ),
            )
        )
    return found


async def matching_alerts_for_skins(
    account: Account, skin_uuids: list[str]
) -> list[Alert]:
    """Fetch alerts for live offers this account has not already been told about."""
    if not skin_uuids:
        return []
    alerts = await Alert.filter(
        account_id=account.puuid,
        account__user_id=account.user_id,
        account__created_at=account.created_at,
        skin_uuid__in=skin_uuids,
    ).select_related("account")
    if not alerts:
        return []
    notified = set(
        await AlertNotification.filter(
            account_id=account.puuid,
            skin_uuid__in=skin_uuids,
            expires__gt=datetime.now(UTC),
        ).values_list("skin_uuid", flat=True)
    )
    return [alert for alert in alerts if alert.skin_uuid not in notified]


async def current_alert_matches(
    user_id: int, matches: tuple[tuple[Alert, Offer], ...]
) -> list[tuple[Alert, Offer]]:
    """Recheck ownership, identity and Night Market opt-outs before each DM."""
    current = {
        alert.id: alert
        for alert in await Alert.filter(
            id__in=[alert.id for alert, _ in matches], account__user_id=user_id
        ).select_related("account__user")
    }
    live = []
    for original, offer in matches:
        alert = current.get(original.id)
        if (
            alert is not None
            and alert.created_at == original.created_at
            and alert.account.puuid == original.account.puuid
            and alert.account.created_at == original.account.created_at
            and (
                offer.discount_price is None
                or alert.account.user.night_market_alerts_enabled
            )
        ):
            live.append((alert, offer))
    return live


async def mark_alerts_notified(
    user_id: int, matches: list[tuple[Alert, Offer]]
) -> None:
    """Record one delivered DM atomically, skipping accounts replaced during send."""
    async with in_transaction():
        accounts = await (
            Account.filter(
                user_id=user_id, puuid__in={a.account.puuid for a, _ in matches}
            )
            .order_by("created_at", "puuid")
            .select_for_update()
        )
        current = {a.puuid: a.created_at for a in accounts}
        rows = [
            AlertNotification(
                account=alert.account,
                skin_uuid=alert.skin_uuid,
                expires=datetime.fromtimestamp(offer.expires, UTC),
            )
            for alert, offer in matches
            if current.get(alert.account.puuid) == alert.account.created_at
        ]
        if rows:
            await AlertNotification.bulk_create(
                rows, on_conflict=["account_id", "skin_uuid"], update_fields=["expires"]
            )


ShopOutcomeHandler = Callable[
    [User, list[tuple[Alert, Offer]], tuple[Account, ShopData] | None],
    Awaitable[int],
]

CredentialsExpiredHandler = Callable[[User, list[str]], Awaitable[int]]


async def retry_lookup[T](operation: Callable[[], Awaitable[T]]) -> T:
    """Retry transient lookups up to three times without replaying deliveries.

    Short host cooldowns are waited out; longer ones raise so the run can finish
    and report the affected accounts as failures.
    """
    for _ in range(2):
        try:
            return await operation()
        except TRANSIENT_DATABASE_ERRORS:
            delay = 5.0
        except ShopUnavailableError as exc:
            if not isinstance(exc.__cause__, RateLimitedError):
                raise
            if exc.__cause__.retry_after > MAX_RATE_LIMIT_WAIT_SECONDS:
                raise
            delay = exc.__cause__.retry_after
        await asyncio.sleep(delay)
    return await operation()


async def run_daily_alerts(
    shop: ShopService,
    *,
    alert_concurrency: int,
    delay_between_alerts_seconds: float,
    dry_run: bool,
    on_shop: ShopOutcomeHandler,
    on_credentials_expired: CredentialsExpiredHandler,
    skip_user: Callable[[int], Awaitable[bool]] | None = None,
) -> dict[str, int]:
    """Check eligible accounts with bounded concurrency and report run totals.

    ``dry_run`` performs the lookups without sending notifications. Each user gets
    one callback for all matching offers and their optional daily shop. Expired
    credentials have a separate callback. Both return delivery failure counts.
    Totals distinguish expired credentials, shop and delivery failures;
    ``failures`` is their sum. ``skip_user`` filters users before account work and
    again before each delivery, so a ban during the run stops further Riot work or
    DMs.
    """
    user_ids = await retry_lookup(user_ids_with_alerts)
    user_ids.update(await retry_lookup(daily_shop_user_ids))
    if skip_user is not None:
        allowed: set[int] = set()
        for user_id in user_ids:
            if not await skip_user(user_id):
                allowed.add(user_id)
        user_ids = allowed
    summary = {
        "users": len(user_ids),
        "shops": 0,
        "alerts": 0,
        "failures": 0,
        "expired_logins": 0,
        "shop_failures": 0,
        "delivery_failures": 0,
    }

    accounts_by_user: dict[int, list[Account]] = defaultdict(list)
    # ponytail: materialize eligible accounts; page users if measured memory grows.
    accounts: list[Account] = []
    for batch in _batched(sorted(user_ids)):
        accounts.extend(await retry_lookup(partial(accounts_for_users, batch)))
    for account in accounts:
        accounts_by_user[account.user_id].append(account)
    alerted_accounts = await retry_lookup(
        lambda: account_ids_with_alerts([account.puuid for account in accounts])
    )

    async def check_account(
        account: Account, has_alerts: bool
    ) -> tuple[Account, ShopData, list[tuple[Alert, Offer]]] | None:
        """Fetch a fresh shop and match offers for the original account owner."""
        storefront = await retry_lookup(
            partial(shop.storefront, account, use_cache=False)
        )
        summary["shops"] += 1
        current = await retry_lookup(
            account.persisted_row().select_related("user").get_or_none
        )
        if current is None:
            return None
        if not has_alerts:
            return current, storefront, []
        offers = _alert_offers(
            storefront, include_night_market=current.user.night_market_alerts_enabled
        )
        found = await retry_lookup(
            partial(matching_alerts_for_skins, account, list(offers))
        )
        return (
            current,
            storefront,
            [(alert, offers[str(alert.skin_uuid)]) for alert in found],
        )

    async def process(user_id: int) -> None:
        """Collect one user's matches across accounts and deliver them together."""
        user_accounts = accounts_by_user.get(user_id, [])
        if not user_accounts or (skip_user is not None and await skip_user(user_id)):
            return
        user = user_accounts[0].user
        current = await retry_lookup(
            lambda: selected_account(user_id, user=user, accounts=user_accounts)
        )
        expired_accounts: list[Account] = []
        matches: list[tuple[Alert, Offer]] = []
        daily_shop: tuple[Account, ShopData] | None = None
        for index, account in enumerate(user_accounts):
            has_alerts = account.puuid in alerted_accounts
            send_daily_shop = (
                user.daily_shop_enabled
                and current is not None
                and account.puuid == current.puuid
            )
            if not has_alerts and not send_daily_shop:
                continue
            if index and skip_user is not None and await skip_user(user_id):
                return
            try:
                result = await check_account(account, has_alerts)
            except AuthenticationRequiredError as exc:
                log.info(
                    "Daily alert credentials expired for Riot account %s of Discord user %s",
                    account_label(
                        getattr(account, "username", None),
                        getattr(account, "puuid", None),
                    ),
                    user_id,
                )
                summary["expired_logins"] += 1
                expired_accounts.append(exc.account or account)
                continue
            except ShopUnavailableError as exc:
                log.warning(
                    "Daily alert shop lookup failed for Riot account %s of Discord user %s: %s",
                    account_label(
                        getattr(account, "username", None),
                        getattr(account, "puuid", None),
                    ),
                    user_id,
                    exc,
                )
                summary["shop_failures"] += 1
                continue
            except TRANSIENT_DATABASE_ERRORS as exc:
                # Stop further lookups but still deliver matches already collected.
                record_database_failure(user_id, exc)
                break
            if result is None:
                continue
            current_account, storefront, found = result
            user = current_account.user
            if (
                send_daily_shop
                and user.daily_shop_enabled
                and user.current_account_id == account.puuid
            ):
                daily_shop = (current_account, storefront)
            matches.extend(found)
            summary["alerts"] += len(found)
            if delay_between_alerts_seconds:
                await asyncio.sleep(delay_between_alerts_seconds)

        if dry_run:
            return
        if matches or daily_shop:
            if skip_user is not None and await skip_user(user_id):
                return
            # Await into a local: `+= await f()` races with other workers.
            failed = await on_shop(user, matches, daily_shop)
            summary["delivery_failures"] += failed
        if expired_accounts:
            failed = await notify_expired(user, expired_accounts)
            summary["delivery_failures"] += failed

    async def notify_expired(user: User, expired: list[Account]) -> int:
        """Recheck expired sessions and mark only those named in a delivered DM."""
        pending = []
        for account in expired:
            row = account.persisted_row().filter(expiry_notice_sent=False)
            current = await retry_lookup(row.get_or_none)
            if current is None:
                continue
            # Rejected tokens may be cleared during lookup. A fresh login has credentials.
            if (
                current.auth_version != account.auth_version
                and current.auth_blob is not None
            ):
                continue
            pending.append(current)
        if not pending or (skip_user is not None and await skip_user(user.id)):
            return 0
        failures = await on_credentials_expired(
            user, [item.username for item in pending]
        )
        if not failures:
            for item in pending:
                session = item.persisted_row().filter(auth_version=item.auth_version)
                await retry_lookup(partial(session.update, expiry_notice_sent=True))
        return failures

    def record_database_failure(user_id: int, exc: Exception) -> None:
        """Count an exhausted database operation without replaying deliveries."""
        log.warning(
            "Daily alert database lookup failed for Discord user %s",
            user_id,
            exc_info=exc,
        )
        summary["shop_failures"] += 1

    user_iterator = iter(user_ids)

    async def worker() -> None:
        """Process users from the shared iterator until it is exhausted."""
        for user_id in user_iterator:
            try:
                await process(user_id)
            except TRANSIENT_DATABASE_ERRORS as exc:
                record_database_failure(user_id, exc)

    async with asyncio.TaskGroup() as task_group:
        for _ in range(min(alert_concurrency, len(user_ids))):
            task_group.create_task(worker())

    summary["failures"] = (
        summary["expired_logins"]
        + summary["shop_failures"]
        + summary["delivery_failures"]
    )
    return summary
