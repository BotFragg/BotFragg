"""Behavior and regression checks for jobs."""

from __future__ import annotations

import asyncio
import logging
from datetime import UTC, datetime, time as utc_time, timedelta
from types import SimpleNamespace, SimpleNamespace as NS
from unittest.mock import AsyncMock, Mock
from uuid import UUID

import aiohttp
import asyncpg
import discord
import pytest
from discord.errors import ConnectionClosed
from tortoise import connections
from tortoise.exceptions import DBConnectionError

from src.cogs import extra as extra_module
from src.cogs.extra import ExtraCog
from src.cogs.tasks import (
    DAILY_BAN_REFRESH_SECONDS,
    PRESENCE_TEXTS,
    TasksCog,
    _dm_locale,
)
from src.cogs.valorant.alerts import AlertsCog
from src.models import (
    Account,
    Alert,
    AlertNotification,
    CommandInvocation,
    ShopOfferObservation,
    User,
)
from src.services import alerts as alert_service
from src.services.accounts import delete_user_data
from src.services.auth import AuthenticationRequiredError
from src.services.catalog import Skin
from src.services.http import HTTPFailureError
from src.services.shop import Offer, ShopData
from tests.helpers import (
    _localized_bot,
    _localized_interaction,
    _NoopModeration,
)


_original_sleep = asyncio.sleep


@pytest.mark.parametrize("mode", ["skin", "daily", "expired"])
@pytest.mark.parametrize("stage", ["fetch", "send"])
@pytest.mark.parametrize(
    "failure", [aiohttp.ServerDisconnectedError, TimeoutError, OSError]
)
async def test_daily_delivery_transport_failure_does_not_stop_or_replay_runs(
    backend_database, monkeypatch, mode, stage, failure
):
    skin = Skin(str(UUID(int=1)), "offer", "Skin", None, None)
    shop = ShopData([Offer(skin, 100, 4_000_000_000)], [], [], 4_000_000_000, None)
    for user_id in (101, 102, 103):
        owner = await User.create(
            id=user_id,
            daily_shop_enabled=mode == "daily",
            current_account_id=str(user_id),
        )
        account = await Account.create(
            puuid=str(user_id), user=owner, username="Synthetic#TEST"
        )
        if mode != "daily":
            await Alert.create(account=account, skin_uuid=skin.uuid)
    delivered = []
    failed = False

    def interrupt(user_id, current_stage):
        nonlocal failed
        if user_id == 101 and current_stage == stage and not failed:
            failed = True
            raise failure("Synthetic Discord disconnect")

    async def fetch_user(user_id):
        await _original_sleep(0)
        interrupt(user_id, "fetch")

        async def send(**kwargs):
            await _original_sleep(0)
            interrupt(user_id, "send")
            delivered.append((cog.daily_alerts.current_loop, user_id))

        return NS(send=send)

    cog = TasksCog(
        _localized_bot(
            config=NS(
                user_agent_interval_minutes=15,
                game_version_interval_minutes=15,
                alert_time_utc=utc_time(0, 0),
                log_flush_interval_seconds=10,
                alert_concurrency=1,
                delay_between_alerts_seconds=0,
                link_item_image=False,
            ),
            wait_until_ready=AsyncMock(),
            get_user=lambda _: None,
            fetch_user=fetch_user,
            emoji_service=NS(
                currency=AsyncMock(return_value="VP"),
                skin_name=lambda name, tier: name,
                skin_emoji=lambda tier: "",
            ),
            shop=NS(
                storefront=AsyncMock(
                    side_effect=AuthenticationRequiredError("Synthetic expired login")
                )
                if mode == "expired"
                else AsyncMock(return_value=shop)
            ),
        )
    )
    today = datetime(2026, 10, 9, tzinfo=UTC)
    tomorrow = today + timedelta(days=1)
    slots = []

    async def wait_until(slot):
        await _original_sleep(0)
        slots.append(slot)

    loop = cog.daily_alerts
    loop.count = 2
    summaries = []
    run = cog.run_alerts

    async def record_run():
        summary = await run()
        summaries.append(summary)
        return summary

    monkeypatch.setattr(cog, "run_alerts", record_run)
    monkeypatch.setattr(loop, "_try_sleep_until", wait_until)
    monkeypatch.setattr(
        loop,
        "_get_next_sleep_time",
        Mock(side_effect=[today, tomorrow, tomorrow + timedelta(days=1)]),
    )
    await loop._loop(cog)
    assert slots == [today, tomorrow]
    expected = [(0, 102), (0, 103), (1, 101)]
    if mode == "daily":
        expected.extend([(1, 102), (1, 103)])
    assert sorted(delivered) == expected
    assert not loop.failed()
    assert [summary["delivery_failures"] for summary in summaries] == [1, 0]
    assert all(summary["shop_failures"] == 0 for summary in summaries)
    assert cog.job_health["daily_alerts"].failures == 1
    assert cog.job_health["daily_alerts"].last_success is not None


@pytest.mark.parametrize("mode", ["alert", "daily"])
@pytest.mark.parametrize("failure", [TimeoutError, OSError])
async def test_delivery_database_failures_are_not_swallowed(
    backend_database, monkeypatch, mode, failure
):
    owner = await User.create(
        id=101, daily_shop_enabled=True, current_account_id="synthetic"
    )
    account = await Account.create(
        puuid="synthetic", user=owner, username="Synthetic#TEST"
    )
    skin = Skin(str(UUID(int=1)), "offer", "Skin", None, None)
    alert = await Alert.create(account=account, skin_uuid=skin.uuid)
    target = NS(send=AsyncMock())
    cog = NS(
        bot=_localized_bot(
            get_user=lambda _: target,
            emoji_service=NS(currency=AsyncMock(return_value="VP")),
        )
    )
    cog._send_alerts = lambda *args: TasksCog._send_alerts(cog, *args)
    cog._send_daily_shop = lambda *args: TasksCog._send_daily_shop(cog, *args)
    sleeps = AsyncMock()
    monkeypatch.setattr("src.services.alerts.asyncio.sleep", sleeps)
    execute_query = AsyncMock(side_effect=failure("Synthetic DB outage"))
    monkeypatch.setattr(connections.get("default"), "execute_query", execute_query)
    with pytest.raises(failure, match="DB outage"):
        await TasksCog._deliver_daily_alert_result(
            cog,
            owner,
            [] if mode == "daily" else [(alert, Offer(skin, 100, 0))],
            (account, ShopData([], [], [], 0, None)) if mode == "daily" else None,
        )
    # Transient failures are retried before the run gives up on this user.
    assert sleeps.await_count == (2 if failure is TimeoutError else 0)
    target.send.assert_not_awaited()


@pytest.mark.usefixtures("database")
@pytest.mark.parametrize("phase", ["matches", "initial"])
async def test_clock_daily_job_does_not_replay_after_exhausted_worker_retries(
    monkeypatch,
    phase,
):
    owner = await User.create(id=101)
    accounts = [
        await Account.create(puuid=f"retry-{i}", user=owner, username="Synthetic#TEST")
        for i in range(2)
    ]
    skin = Skin(str(UUID(int=1)), "offer", "Skin", None, None)
    for account in accounts:
        await Alert.create(account=account, skin_uuid=skin.uuid)
    config = NS(
        user_agent_interval_minutes=15,
        game_version_interval_minutes=15,
        alert_time_utc=utc_time(0, 0),
        log_flush_interval_seconds=10,
        alert_concurrency=1,
        delay_between_alerts_seconds=0,
    )
    cog = TasksCog(
        NS(
            config=config,
            wait_until_ready=AsyncMock(),
            moderation=_NoopModeration(),
            shop=NS(
                storefront=AsyncMock(
                    return_value=ShopData(
                        [Offer(skin, 100, 4_000_000_000)], [], [], 4_000_000_000, None
                    )
                )
            ),
        )
    )
    delivery = AsyncMock(return_value=0)
    monkeypatch.setattr(cog, "_deliver_daily_alert_result", delivery)
    original = alert_service.matching_alerts_for_skins
    failed = 0

    async def matches(account, skins):
        nonlocal failed
        if account.puuid == accounts[1].puuid and failed < 3:
            failed += 1
            raise DBConnectionError("Synthetic outage")
        return await original(account, skins)

    if phase == "matches":
        monkeypatch.setattr(alert_service, "matching_alerts_for_skins", matches)
    else:
        monkeypatch.setattr(
            alert_service,
            "user_ids_with_alerts",
            AsyncMock(
                side_effect=[
                    DBConnectionError("Synthetic outage"),
                    DBConnectionError("Synthetic outage"),
                    DBConnectionError("Synthetic outage"),
                    {owner.id},
                ]
            ),
        )
    monkeypatch.setattr(alert_service.asyncio, "sleep", AsyncMock())
    today = datetime(2026, 10, 9, tzinfo=UTC)
    tomorrow = today + timedelta(days=1)
    slots = []

    async def wait_until(slot):
        await _original_sleep(0)
        slots.append(slot)

    loop = cog.daily_alerts
    loop.count = 2
    monkeypatch.setattr(loop, "_try_sleep_until", wait_until)
    monkeypatch.setattr(
        loop,
        "_get_next_sleep_time",
        Mock(side_effect=[today, tomorrow, tomorrow + timedelta(days=1)]),
    )
    await loop._loop(cog)
    assert slots == [today, tomorrow]
    assert [
        [alert.account.puuid for alert, _ in call.args[1]]
        for call in delivery.await_args_list
    ] == (
        [[accounts[0].puuid], [accounts[0].puuid, accounts[1].puuid]]
        if phase == "matches"
        else [[accounts[0].puuid, accounts[1].puuid]]
    )
    assert cog.job_health["daily_alerts"].failures == 1
    assert cog.job_health["daily_alerts"].last_success is not None


@pytest.mark.parametrize(
    ("mode", "stage", "change"),
    [
        ("daily", "fetch", "delete"),
        ("daily", "currency", "relink"),
        ("daily", "currency", "disable"),
        ("daily", "currency", "switch"),
        ("alert", "fetch", "delete"),
        ("alert", "fetch", "relink"),
        ("alert", "fetch", "remove"),
        ("alert", "currency", "remove"),
        ("alert", "currency", "relink"),
        ("alert", "currency", "disable_market"),
    ],
)
@pytest.mark.usefixtures("backend_database")
async def test_notifications_recheck_identity_and_preferences(mode, stage, change):
    owner = await User.create(
        id=101, daily_shop_enabled=True, current_account_id="synthetic"
    )
    account = await Account.create(
        puuid="synthetic", user=owner, username="FormerName#TEST"
    )
    skin = Skin(str(UUID(int=1)), "offer", "Skin", None, None)
    alert = await Alert.create(account=account, skin_uuid=skin.uuid)
    offer = Offer(skin, 100, 4_000_000_000)
    if change == "disable_market":
        offer.discount_price = 50
    target = NS(send=AsyncMock())

    async def mutate(wait):
        if wait != stage:
            return
        if change == "delete":
            await delete_user_data(owner.id)
        elif change == "relink":
            await account.delete()
            other = await User.create(id=202)
            await Account.create(
                puuid=account.puuid, user=other, username="NewName#TEST"
            )
        elif change == "remove":
            await alert.delete()
        elif change == "disable_market":
            await User.filter(id=owner.id).update(night_market_alerts_enabled=False)
        else:
            await User.filter(id=owner.id).update(
                **(
                    {"daily_shop_enabled": False}
                    if change == "disable"
                    else {"current_account_id": "other"}
                )
            )

    async def fetch_user(_):
        await mutate("fetch")
        return target

    async def currency(_):
        await mutate("currency")
        return "VP"

    bot = _localized_bot(
        get_user=lambda _: None,
        fetch_user=fetch_user,
        emoji_service=NS(
            currency=currency,
            skin_name=lambda name, tier: name,
            skin_emoji=lambda tier: "",
        ),
        config=NS(link_item_image=False),
    )
    cog = NS(bot=bot)
    cog._send_alerts = lambda *args: TasksCog._send_alerts(cog, *args)
    cog._send_daily_shop = lambda *args: TasksCog._send_daily_shop(cog, *args)
    shop = ShopData([offer], [], [], 4_000_000_000, None)
    # The recipient is resolved once, before either delivery helper re-reads its row.
    result = await TasksCog._deliver_daily_alert_result(
        cog,
        owner,
        [] if mode == "daily" else [(alert, offer)],
        (account, shop) if mode == "daily" else None,
    )
    assert result == 0
    target.send.assert_not_awaited()


async def test_shard_status_retries_saved_message_id_without_posting_twice(monkeypatch):
    class Channel(discord.abc.Messageable):
        async def _get_channel(self):
            return self

    channel = Channel()
    message = NS(id=111, edit=AsyncMock())
    channel.send = AsyncMock(return_value=message)
    channel.fetch_message = AsyncMock(return_value=message)
    save = AsyncMock(side_effect=[DBConnectionError("Synthetic failed save"), None])
    monkeypatch.setattr(
        extra_module, "get_shard_status_message_id", AsyncMock(return_value=None)
    )
    monkeypatch.setattr(extra_module, "save_shard_status_message", save)
    cog = ExtraCog(
        NS(
            config=NS(shard_status_channel_id=101),
            shards={},
            get_channel=lambda _: channel,
        )
    )
    with pytest.raises(DBConnectionError):
        await cog._update_shard_status()
    await cog._update_shard_status()
    channel.send.assert_awaited_once()
    message.edit.assert_awaited_once()
    assert save.await_count == 2 and save.await_args.args == (101, 111)


@pytest.mark.usefixtures("database")
async def test_shard_status_names_the_shards_hidden_by_the_field_limit(monkeypatch):
    """Shards beyond Discord's 25 fields must still be accounted for."""

    class Channel(discord.abc.Messageable):
        async def _get_channel(self):
            return self

    channel = Channel()
    channel.send = AsyncMock(return_value=NS(id=111))
    monkeypatch.setattr(
        extra_module, "get_shard_status_message_id", AsyncMock(return_value=None)
    )
    monkeypatch.setattr(extra_module, "save_shard_status_message", AsyncMock())
    shards = {index: NS(latency=0.01) for index in range(26)}
    cog = ExtraCog(
        NS(
            config=NS(shard_status_channel_id=101),
            shards=shards,
            guilds=[],
            get_shard=shards.__getitem__,
            get_channel=lambda _: channel,
        )
    )

    await cog._update_shard_status()

    card = channel.send.await_args.kwargs["embed"]
    assert len(card.fields) == 25
    assert card.footer.text == "Shards 25-25 omitted"


@pytest.mark.usefixtures("database")
@pytest.mark.parametrize(
    "outcome", ["unavailable", "expired", "delivery", "expired_delivery", "success"]
)
async def test_daily_health_reports_outcomes_and_recovers(outcome):
    from src.models import Account, User
    from src.services.auth import AuthenticationRequiredError
    from src.services.shop import ShopUnavailableError

    user = await User.create(
        id=101, daily_shop_enabled=True, current_account_id="daily"
    )
    await Account.create(puuid="daily", user=user, username="Player#NA")
    target = NS(send=AsyncMock())
    shop = NS(storefront=AsyncMock(return_value=ShopData([], [], [], 0, None)))
    bot = _localized_bot(
        config=NS(
            user_agent_interval_minutes=15,
            game_version_interval_minutes=15,
            alert_time_utc=utc_time(0, 0),
            log_flush_interval_seconds=10,
            alert_concurrency=1,
            delay_between_alerts_seconds=0,
            link_item_image=False,
        ),
        shop=shop,
        get_user=lambda _: target,
        emoji_service=NS(currency=AsyncMock(return_value="VP")),
    )
    if outcome == "unavailable":
        shop.storefront.side_effect = ShopUnavailableError("synthetic outage")
    elif outcome in {"expired", "expired_delivery"}:
        shop.storefront.side_effect = AuthenticationRequiredError("expired")
    if outcome in {"delivery", "expired_delivery"}:
        target.send.side_effect = discord.HTTPException(
            NS(status=403, reason="Forbidden"), "synthetic blocked DM"
        )
    cog = TasksCog(bot)
    state = cog.job_health["daily_alerts"]
    await cog.daily_alerts()
    assert state.snapshot(running=True, failed=False, now=0)["healthy"] is (
        outcome in {"expired", "success"}
    )
    assert state.failures == int(
        outcome in {"unavailable", "delivery", "expired_delivery"}
    )
    assert (
        state.last_success is None if state.failures else state.last_success is not None
    )

    shop.storefront.side_effect = None
    target.send.side_effect = None
    await cog.daily_alerts()
    assert state.snapshot(running=True, failed=False, now=0)["healthy"] is True


async def test_refresh_loop_survives_transient_http_failure():
    bot = SimpleNamespace(
        config=SimpleNamespace(
            user_agent_interval_minutes=15,
            game_version_interval_minutes=15,
            alert_time_utc=datetime.now(UTC).time(),
            log_flush_interval_seconds=10,
        ),
        wait_until_ready=AsyncMock(),
        auth=SimpleNamespace(
            refresh_version=AsyncMock(side_effect=HTTPFailureError("synthetic timeout"))
        ),
        shop=SimpleNamespace(prune_expired=lambda: None),
        catalog=SimpleNamespace(refresh=AsyncMock(), refresh_game_metadata=AsyncMock()),
    )
    cog = TasksCog(bot)
    loop = cog.version_refresh
    task = loop.start()
    try:
        await asyncio.wait_for(asyncio.shield(task), timeout=0.2)
    except HTTPFailureError:
        pass
    except TimeoutError:
        pass
    finally:
        loop.cancel()
        await asyncio.gather(task, return_exceptions=True)
    assert not loop.failed()


async def test_clock_scheduled_daily_job_recovers_database_read_in_same_run(
    monkeypatch,
):
    lookup = AsyncMock(side_effect=[DBConnectionError("Synthetic restart"), set()])
    delay = AsyncMock()
    monkeypatch.setattr(alert_service, "user_ids_with_alerts", lookup)
    monkeypatch.setattr(
        alert_service, "daily_shop_user_ids", AsyncMock(return_value=set())
    )
    monkeypatch.setattr(alert_service.asyncio, "sleep", delay)
    cog = TasksCog(
        NS(
            config=NS(
                user_agent_interval_minutes=15,
                game_version_interval_minutes=15,
                alert_time_utc=(datetime.now(UTC) + timedelta(seconds=1)).timetz(),
                log_flush_interval_seconds=10,
                alert_concurrency=1,
                delay_between_alerts_seconds=0,
            ),
            wait_until_ready=AsyncMock(),
            moderation=_NoopModeration(),
            shop=NS(),
        )
    )
    complete = asyncio.Event()
    original = cog.run_alerts

    async def run():
        summary = await original()
        complete.set()
        return summary

    cog.run_alerts = run
    task = cog.daily_alerts.start()
    try:
        await asyncio.wait_for(complete.wait(), 5)
        assert lookup.await_count == 2
        delay.assert_any_await(5)
        assert cog.job_health["daily_alerts"].last_success is not None
        assert not cog.daily_alerts.failed()
    finally:
        cog.daily_alerts.cancel()
        await asyncio.gather(task, return_exceptions=True)


@pytest.mark.parametrize("job", ["daily", "shard"])
async def test_database_connection_loss_does_not_permanently_stop_jobs(
    job, monkeypatch
):
    config = NS(
        user_agent_interval_minutes=15,
        game_version_interval_minutes=15,
        alert_time_utc=utc_time(0, 0),
        log_flush_interval_seconds=10,
        shard_status_channel_id=101,
    )
    bot = NS(config=config, wait_until_ready=AsyncMock(), shards={})
    failure = asyncpg.exceptions.ConnectionDoesNotExistError(
        "Synthetic database restart"
    )
    if job == "daily":
        cog = TasksCog(bot)
        cog.run_alerts = AsyncMock(side_effect=failure)
        loop = cog.daily_alerts
    else:
        import src.cogs.extra as module

        class Channel(discord.abc.Messageable):
            async def _get_channel(self):
                return self

        bot.get_channel = lambda channel_id: Channel()
        monkeypatch.setattr(
            module, "get_shard_status_message_id", AsyncMock(side_effect=failure)
        )
        cog = ExtraCog(bot)
        loop = cog.shard_status
    loop.change_interval(seconds=0.01)
    task = loop.start()
    try:
        await asyncio.wait_for(asyncio.shield(task), 0.1)
    except (
        asyncpg.exceptions.ConnectionDoesNotExistError,
        DBConnectionError,
        TimeoutError,
    ):
        pass
    finally:
        loop.cancel()
        await asyncio.gather(task, return_exceptions=True)
    assert not loop.failed(), (
        "One transient database outage permanently killed the loop"
    )


async def test_successful_background_job_remains_running():
    config = NS(
        user_agent_interval_minutes=15,
        game_version_interval_minutes=15,
        alert_time_utc=utc_time(0, 0),
        log_flush_interval_seconds=10,
    )
    cog = TasksCog(NS(config=config, wait_until_ready=AsyncMock()))
    cog.run_alerts = AsyncMock(
        return_value={"shop_failures": 0, "delivery_failures": 0}
    )
    loop = cog.daily_alerts
    loop.change_interval(seconds=0.01)
    task = loop.start()
    try:
        await asyncio.wait_for(asyncio.shield(task), 0.05)
    except TimeoutError:
        pass
    finally:
        loop.cancel()
        await asyncio.gather(task, return_exceptions=True)
    assert not loop.failed() and cog.run_alerts.await_count > 0


async def test_run_alerts_forces_a_ban_reload_and_passes_the_skip_predicate(
    monkeypatch,
) -> None:
    """The daily run must force a reload and use the moderation predicate."""
    calls: list[str] = []

    async def reload_bans() -> None:
        await _original_sleep(0)
        calls.append("reload")

    moderation = NS(
        reload=AsyncMock(side_effect=reload_bans),
        refresh_if_stale=AsyncMock(),
        is_banned=Mock(side_effect=lambda user_id, guild_id: user_id == 7),
        is_pattern_banned=Mock(side_effect=lambda user_id: user_id == 9),
    )
    bot = _localized_bot(
        config=NS(
            user_agent_interval_minutes=15,
            game_version_interval_minutes=15,
            alert_time_utc=utc_time(0, 0),
            log_flush_interval_seconds=10,
            alert_concurrency=1,
            delay_between_alerts_seconds=0,
        ),
        wait_until_ready=AsyncMock(),
        moderation=moderation,
        shop=NS(),
    )
    cog = TasksCog(bot)
    summary = {
        "users": 0,
        "shops": 0,
        "alerts": 0,
        "failures": 0,
        "expired_logins": 0,
        "shop_failures": 0,
        "delivery_failures": 0,
    }

    async def daily(*args: object, **kwargs: object) -> dict[str, int]:
        await _original_sleep(0)
        calls.append("run")
        return summary

    run_daily = AsyncMock(side_effect=daily)
    monkeypatch.setattr("src.cogs.tasks.run_daily_alerts", run_daily)

    result = await cog.run_alerts()

    assert result == summary
    assert calls == ["reload", "run"]
    moderation.reload.assert_awaited_once()
    skip_user = run_daily.await_args.kwargs["skip_user"]
    assert await skip_user(7) is True
    assert await skip_user(9) is True
    assert await skip_user(8) is False
    assert moderation.refresh_if_stale.await_count == 3
    assert all(
        call.kwargs["max_age"] == DAILY_BAN_REFRESH_SECONDS
        for call in moderation.refresh_if_stale.await_args_list
    )


@pytest.mark.parametrize(
    "failure_type",
    [
        asyncpg.exceptions.ConnectionDoesNotExistError,
        ConnectionRefusedError,
        TimeoutError,
    ],
)
async def test_database_failure_inside_daily_worker_does_not_kill_loop(
    monkeypatch, failure_type
):
    import src.services.alerts as module

    failure = failure_type("Synthetic worker DB outage")
    monkeypatch.setattr(module, "user_ids_with_alerts", AsyncMock(return_value={101}))
    monkeypatch.setattr(module, "daily_shop_user_ids", AsyncMock(return_value=set()))
    user = NS(id=101)
    account = NS(user_id=101, user=user, puuid="synthetic")
    query = NS(order_by=AsyncMock(return_value=[account]))
    query.select_related = lambda *args: query
    monkeypatch.setattr(module.Account, "filter", lambda **kwargs: query)
    monkeypatch.setattr(
        module, "account_ids_with_alerts", AsyncMock(return_value=set())
    )
    monkeypatch.setattr(module, "selected_account", AsyncMock(side_effect=failure))
    config = NS(
        user_agent_interval_minutes=15,
        game_version_interval_minutes=15,
        alert_time_utc=utc_time(0, 0),
        log_flush_interval_seconds=10,
        alert_concurrency=1,
        delay_between_alerts_seconds=0,
    )
    cog = TasksCog(
        NS(
            config=config,
            wait_until_ready=AsyncMock(),
            moderation=_NoopModeration(),
            shop=NS(),
        )
    )
    loop = cog.daily_alerts
    loop.change_interval(seconds=0.01)
    task = loop.start()
    group: ExceptionGroup | None = None
    try:
        await asyncio.wait_for(asyncio.shield(task), 0.1)
    except ExceptionGroup as exc:
        group = exc
    except DBConnectionError, TimeoutError:
        pass
    finally:
        loop.cancel()
        await asyncio.gather(task, return_exceptions=True)
    if group is not None:
        assert len(group.exceptions) == 1
        assert isinstance(group.exceptions[0], type(failure))
    assert not loop.failed(), (
        "TaskGroup-wrapped database failure permanently killed the daily loop"
    )


@pytest.mark.parametrize(
    "failure_type",
    [
        asyncpg.exceptions.ConnectionDoesNotExistError,
        ConnectionRefusedError,
        TimeoutError,
    ],
)
@pytest.mark.parametrize("unknown_type", [ValueError, FileNotFoundError])
async def test_daily_job_keeps_unrelated_worker_errors_visible(
    failure_type, unknown_type
):
    cog = TasksCog(
        NS(
            config=NS(
                user_agent_interval_minutes=15,
                game_version_interval_minutes=15,
                alert_time_utc=utc_time(0, 0),
                log_flush_interval_seconds=10,
            )
        )
    )
    unknown = unknown_type("Synthetic implementation error")
    cog.run_alerts = AsyncMock(
        side_effect=ExceptionGroup(
            "mixed",
            [
                failure_type("Synthetic outage"),
                unknown,
            ],
        )
    )
    with pytest.RaisesGroup(unknown_type) as raised:
        await cog.daily_alerts()
    assert raised.value.subgroup(lambda error: error is unknown) is not None


async def test_daily_job_logs_the_transient_failure(caplog):
    """A swallowed transient failure must still leave its traceback in the logs."""
    cog = TasksCog(
        NS(
            config=NS(
                user_agent_interval_minutes=15,
                game_version_interval_minutes=15,
                alert_time_utc=utc_time(0, 0),
                log_flush_interval_seconds=10,
            )
        )
    )
    cog.run_alerts = AsyncMock(side_effect=DBConnectionError("Synthetic outage"))

    with caplog.at_level(logging.WARNING):
        await cog.daily_alerts()

    records = [r for r in caplog.records if r.message == "Daily alert run failed"]
    assert records and records[0].exc_info is not None


@pytest.mark.parametrize(
    "failure",
    [
        asyncpg.exceptions.ConnectionDoesNotExistError,
        asyncpg.exceptions.AdminShutdownError,
        asyncpg.exceptions.CrashShutdownError,
        asyncpg.exceptions.CannotConnectNowError,
        DBConnectionError,
        ConnectionRefusedError,
        TimeoutError,
    ],
)
async def test_daily_job_retries_and_recovers(failure, monkeypatch):
    from discord.ext.tasks import ExponentialBackoff

    monkeypatch.setattr(ExponentialBackoff, "delay", lambda self: 0)
    cog = TasksCog(
        NS(
            config=NS(
                user_agent_interval_minutes=15,
                game_version_interval_minutes=15,
                alert_time_utc=utc_time(0, 0),
                log_flush_interval_seconds=10,
            ),
            wait_until_ready=AsyncMock(),
        )
    )
    recovered = asyncio.Event()
    calls = 0

    async def run():
        nonlocal calls
        calls += 1
        if calls == 1:
            raise failure("Synthetic outage")
        recovered.set()
        await asyncio.Event().wait()

    cog.run_alerts = run
    cog.daily_alerts.change_interval(seconds=0.01)
    task = cog.daily_alerts.start()
    try:
        await asyncio.wait_for(recovered.wait(), 1)
        assert calls == 2 and not cog.daily_alerts.failed()
    finally:
        cog.daily_alerts.cancel()
        await asyncio.gather(task, return_exceptions=True)


async def test_tasks_cog_awaits_cancelled_background_loops(
    monkeypatch, tmp_path
) -> None:
    """Verify that tasks cog awaits cancelled background loops."""
    finished = 0

    async def worker() -> None:
        """Simulate the cancellable background task used by the test."""
        nonlocal finished
        try:
            await asyncio.Event().wait()
        finally:
            finished += 1

    class Loop:
        """Expose a running task and record cancellation for cog-shutdown assertions."""

        def __init__(self, task: asyncio.Task[None]) -> None:
            """Retain the worker task whose shutdown and cancellation are asserted."""
            self.task = task

        def get_task(self) -> asyncio.Task[None]:
            """Return the fake background loop's current task."""
            return self.task

        def cancel(self) -> None:
            """Cancel the fake task and record the cancellation."""
            self.task.cancel()

    monkeypatch.setattr("src.cogs.tasks.HEALTH_PATH", tmp_path / "health.json")
    loops = [Loop(asyncio.create_task(worker())) for _ in range(7)]
    await asyncio.sleep(0)
    cog = SimpleNamespace(
        daily_alerts=loops[0],
        version_refresh=loops[1],
        analytics_retention=loops[2],
        rotate_presence=loops[3],
        log_flush=loops[4],
        health_watch=loops[5],
        topgg_stats=loops[6],
        discord_log_handler=logging.NullHandler(),
    )

    await TasksCog.cog_unload(cog)

    assert finished == 7
    assert all(loop.get_task().done() for loop in loops)


async def test_task_notifications_handle_http_errors_while_fetching_user(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify that task notifications handle HTTP errors while fetching user."""
    fetched_ids: list[int] = []

    async def fetch_user(user_id: int) -> None:
        """Return the configured Discord user fixture."""
        await _original_sleep(0)
        fetched_ids.append(user_id)
        raise discord.HTTPException(
            SimpleNamespace(status=503, reason="Unavailable"), "unavailable"
        )

    async def currency(_name: str) -> str:
        """Return a stable currency marker for embed assertions."""
        await _original_sleep(0)
        return "VP"

    bot = _localized_bot(
        get_user=lambda _user_id: None,
        fetch_user=fetch_user,
        emoji_service=SimpleNamespace(
            currency=currency, skin_name=lambda name, _tier_uuid: name
        ),
        config=SimpleNamespace(link_item_image=False),
    )
    cog = SimpleNamespace(bot=bot)
    user_id = 123

    monkeypatch.setattr("src.cogs.tasks.offer_cards", lambda *_args, **_kwargs: [])

    delivery_failures = await TasksCog._deliver_daily_alert_result(
        cog,
        NS(id=user_id, locale="en-US"),
        [
            (
                SimpleNamespace(id=1, account=SimpleNamespace(username="Player#NA")),
                SimpleNamespace(
                    skin=SimpleNamespace(name="Skin", icon=None, tier_uuid=None),
                    expires=0,
                ),
            )
        ],
        None,
    )
    notice_failures = await TasksCog._credentials_expired(
        cog, NS(id=user_id, locale="en-US"), ["Player#NA"]
    )

    assert fetched_ids == [user_id, user_id]
    assert delivery_failures == 1 and notice_failures == 1


def test_dm_locale_uses_the_saved_value_and_falls_back() -> None:
    """A saved locale wins; unknown or missing values fall back to English."""
    assert _dm_locale(NS(locale="de")) is discord.Locale.german
    assert _dm_locale(NS(locale="not-a-locale")) is discord.Locale.american_english
    assert _dm_locale(None) is discord.Locale.american_english


async def test_expired_credentials_dm_uses_the_saved_locale() -> None:
    """The expired-session notice should follow the stored locale and offer login."""
    sent: dict[str, object] = {}

    class Target:
        """Capture the notice DM."""

        async def send(self, **kwargs: object) -> None:
            """Store the DM arguments."""
            sent.update(kwargs)

    bot = _localized_bot(get_user=lambda _: Target())
    cog = SimpleNamespace(bot=bot)

    failures = await TasksCog._credentials_expired(
        cog, NS(id=101, locale="de"), ["Main#NA", "Alt_One#EU"]
    )

    assert failures == 0
    assert (
        sent["embed"].description
        == bot.translator.text(discord.Locale.german, "alerts-credentials-expired")
        + "\n\n• Main#NA\n• Alt\\_One#EU"
    )
    button = sent["view"].children[0].item
    assert button.custom_id == "botfragg:login_start:101:"
    assert button.label == bot.translator.text(discord.Locale.german, "login-button")


async def test_alert_dm_uses_the_saved_locale() -> None:
    """A skin alert DM should render in the stored Discord locale."""
    sent: dict[str, object] = {}

    class Target:
        """Capture the alert DM."""

        async def send(self, **kwargs: object) -> None:
            """Store the DM arguments."""
            sent.update(kwargs)

    skin = Skin(str(UUID(int=1)), "offer", "Prime Vandal", None, None)
    bot = _localized_bot(
        emoji_service=NS(
            currency=AsyncMock(return_value="VP"),
            skin_name=lambda name, _tier: name,
        ),
        config=NS(link_item_image=False),
    )
    alert = NS(id=1, account=NS(username="Player#TEST", user_id=101, puuid="one"))

    delivered = await TasksCog._send_alerts(
        SimpleNamespace(bot=bot),
        Target(),
        [(alert, Offer(skin, 1775, 4_000_000_000))],
        discord.Locale.german,
        "VP",
    )

    assert delivered
    assert "im täglichen Shop" in sent["embeds"][0].description


async def test_extra_cog_awaits_cancelled_background_loop() -> None:
    """Verify that extra cog awaits cancelled background loop."""
    finished = asyncio.Event()

    async def worker() -> None:
        """Simulate the cancellable background task used by the test."""
        try:
            await asyncio.Event().wait()
        finally:
            finished.set()

    task = asyncio.create_task(worker())
    await asyncio.sleep(0)

    class Loop:
        """Expose a running task and record cancellation for cog-shutdown assertions."""

        def get_task(self) -> asyncio.Task[None]:
            """Return the fake background loop's current task."""
            return task

        def cancel(self) -> None:
            """Cancel the fake task and record the cancellation."""
            task.cancel()

    await ExtraCog.cog_unload(SimpleNamespace(shard_status=Loop()))

    assert finished.is_set()
    assert task.done()


@pytest.mark.parametrize("fail", [False, True])
async def test_daily_delivery_groups_matches_and_marks_only_delivered_offers(
    backend_database, fail
):
    """One DM covers daily and discounted offers, with individual removal controls."""
    owner = await User.create(id=101)
    account = await Account.create(
        puuid="synthetic", user=owner, username="Synthetic#TEST"
    )
    alerts = [
        await Alert.create(account=account, skin_uuid=UUID(int=index))
        for index in range(1, 4)
    ]
    skins = [
        Skin(str(a.skin_uuid), "offer", f"Skin {a.id}", None, None) for a in alerts
    ]
    offers = [
        Offer(skins[0], 100, 4_000_000_000),
        Offer(skins[1], 1775, 4_000_000_100, 1000, 44),
        Offer(skins[2], 200, 4_000_000_000),
    ]
    target = NS(send=AsyncMock(side_effect=OSError("offline") if fail else None))
    fetched: list[int] = []

    async def fetch_user(user_id):
        await _original_sleep(0)
        fetched.append(user_id)
        return target

    bot = _localized_bot(
        get_user=lambda _user_id: None,
        fetch_user=fetch_user,
        register_component=lambda *_: None,
        catalog=NS(get_skin={s.uuid: s for s in skins}.get),
        emoji_service=NS(
            currency=AsyncMock(return_value="VP"),
            skin_name=lambda name, _tier_uuid: name,
            skin_emoji=lambda _tier_uuid: "",
        ),
    )
    cog = NS(bot=bot)
    cog._send_alerts = lambda *args: TasksCog._send_alerts(cog, *args)

    result = await TasksCog._deliver_daily_alert_result(
        cog,
        owner,
        list(zip(alerts, offers, strict=True)),
        None,
    )

    assert result == int(fail)
    assert fetched == [owner.id]
    target.send.assert_awaited_once()
    if fail:
        assert not await AlertNotification.exists()
        return
    sent = target.send.await_args.kwargs
    assert len(sent["embeds"]) == 3
    assert "daily shop" in sent["embeds"][0].description
    assert "Night Market" in sent["embeds"][1].description
    assert "1,000" in sent["embeds"][1].description
    for alert, offer in zip(alerts, offers, strict=True):
        marker = await AlertNotification.get(account=account, skin_uuid=alert.skin_uuid)
        assert marker.expires == datetime.fromtimestamp(offer.expires, UTC)

    controls = sent["view"]
    assert [b.payload for b in controls.children] == [str(a.id) for a in alerts]
    assert all(b.owner_id == owner.id for b in controls.children)
    button = controls.children[1]
    interaction = _localized_interaction(
        user=NS(id=owner.id),
        message=NS(
            components=[discord.ActionRow(row) for row in controls.to_components()]
        ),
        data={"custom_id": button.item.custom_id},
        response=NS(defer=AsyncMock(), is_done=lambda: True),
        followup=NS(send=AsyncMock()),
    )
    await AlertsCog(bot).remove_alert(interaction, button.payload)
    assert not await Alert.exists(id=alerts[1].id)
    assert await Alert.all().count() == 2
    remaining = interaction.edit_original_response.await_args.kwargs["view"]
    assert [c.custom_id for c in remaining.children] == [
        controls.children[0].item.custom_id,
        controls.children[2].item.custom_id,
    ]


def _alert_cog(target, storefront):
    """Run the daily job with a fake Discord recipient and Riot storefront."""
    return TasksCog(
        _localized_bot(
            config=NS(
                user_agent_interval_minutes=15,
                alert_time_utc=utc_time(0, 0),
                log_flush_interval_seconds=10,
                alert_concurrency=1,
                delay_between_alerts_seconds=0,
                link_item_image=False,
            ),
            wait_until_ready=AsyncMock(),
            get_user=lambda _: target,
            emoji_service=NS(
                currency=AsyncMock(return_value="VP"),
                skin_name=lambda name, _tier_uuid: name,
                skin_emoji=lambda _tier_uuid: "",
            ),
            shop=NS(storefront=storefront),
        )
    )


@pytest.mark.parametrize("daily_enabled", [False, True])
async def test_same_skin_across_accounts_shares_one_dm(backend_database, daily_enabled):
    owner = await User.create(
        id=101, daily_shop_enabled=daily_enabled, current_account_id="main"
    )
    main = await Account.create(puuid="main", user=owner, username="Main#NA")
    alt = await Account.create(puuid="alt", user=owner, username="Alt#EU")
    skin = Skin(str(UUID(int=1)), "offer", "Prime Vandal", None, None)
    first = await Alert.create(account=main, skin_uuid=skin.uuid)
    second = await Alert.create(account=alt, skin_uuid=skin.uuid)
    await AlertNotification.create(
        account=main, skin_uuid=skin.uuid, expires=datetime(2020, 1, 1, tzinfo=UTC)
    )
    regular = Offer(skin, 1775, 4_000_000_000)
    night = Offer(skin, 1775, 4_000_000_100, 1000, 44)

    def storefront(account, *, use_cache):
        assert not use_cache
        if account.puuid == main.puuid:
            return ShopData([regular], [], [], regular.expires, None)
        return ShopData([], [], [night], regular.expires, night.expires)

    target = NS(send=AsyncMock())
    cog = _alert_cog(target, AsyncMock(side_effect=storefront))
    summary = await cog.run_alerts()
    assert summary["alerts"] == 2 and summary["failures"] == 0
    assert target.send.await_count == 1 + daily_enabled
    combined = target.send.await_args_list[0].kwargs
    cards = combined["embeds"]
    buttons = combined["view"].children
    assert len(cards) == len(buttons) == 2
    for i, (account, alert, offer) in enumerate(
        ((main, first, regular), (alt, second, night))
    ):
        assert account.username in cards[i].description
        assert skin.name in cards[i].description
        assert account.username in buttons[i].item.label
        assert buttons[i].payload == str(alert.id)
        assert buttons[i].owner_id == owner.id
        marker = await AlertNotification.get(account=account, skin_uuid=skin.uuid)
        assert marker.expires == datetime.fromtimestamp(offer.expires, UTC)
    assert "daily shop" in cards[0].description
    assert "Night Market" in cards[1].description and "1,000" in cards[1].description
    if daily_enabled:
        daily = target.send.await_args_list[1].kwargs
        assert main.username in daily["embeds"][0].description
        assert any(b.action == "disable_daily_shop" for b in daily["view"].children)
    target.send.reset_mock()
    assert (await cog.run_alerts())["alerts"] == 0
    assert target.send.await_count == int(daily_enabled)

    interaction = _localized_interaction(
        user=NS(id=owner.id),
        message=NS(
            components=[
                discord.ActionRow(row) for row in combined["view"].to_components()
            ]
        ),
        data={"custom_id": buttons[1].item.custom_id},
    )
    cog.bot.catalog = NS(get_skin=lambda _: skin)
    cog.bot.register_component = lambda *_: None
    await AlertsCog(cog.bot).remove_alert(interaction, buttons[1].payload)
    assert await Alert.exists(id=first.id)
    assert not await Alert.exists(id=second.id)
    assert (
        alt.username in interaction.followup.send.await_args.kwargs["embed"].description
    )
    remaining = interaction.edit_original_response.await_args.kwargs["view"]
    assert [b.custom_id for b in remaining.children] == [buttons[0].item.custom_id]


async def test_combined_alerts_retry_only_the_failed_batch(backend_database):
    owner = await User.create(id=101)
    skins = [
        Skin(str(UUID(int=i)), "offer", f"Skin {i}", None, None) for i in range(1, 5)
    ]
    for name in ("Main", "Alt", "Third"):
        account = await Account.create(puuid=name, user=owner, username=f"{name}#NA")
        for skin in skins:
            await Alert.create(account=account, skin_uuid=skin.uuid)
    offers = [Offer(skin, 1775, 4_000_000_000) for skin in skins]
    target = NS(send=AsyncMock(side_effect=[None, OSError("offline"), None]))
    cog = _alert_cog(
        target, AsyncMock(return_value=ShopData(offers, [], [], 4_000_000_000, None))
    )

    summary = await cog.run_alerts()
    assert summary["alerts"] == 12 and summary["delivery_failures"] == 1
    assert await AlertNotification.all().count() == 10
    assert (await cog.run_alerts())["alerts"] == 2
    assert await AlertNotification.all().count() == 12
    batches = [call.kwargs["view"].children for call in target.send.await_args_list]
    assert [len(batch) for batch in batches] == [10, 2, 2]
    assert {b.payload for b in batches[1]} == {b.payload for b in batches[2]}


@pytest.mark.usefixtures("database")
async def test_night_market_alert_is_delivered_once_per_live_offer() -> None:
    """Two daily runs over the same Night Market send one priced DM."""
    owner = await User.create(id=101)
    account = await Account.create(
        puuid="synthetic", user=owner, username="Synthetic#TEST"
    )
    skin = Skin(str(UUID(int=1)), "offer", "Skin", None, None)
    alert = await Alert.create(account=account, skin_uuid=skin.uuid)
    night = Offer(skin, 1775, 4_000_000_000, 1000, 44)
    target = NS(send=AsyncMock())
    cog = _alert_cog(
        target,
        AsyncMock(return_value=ShopData([], [], [night], 4_000_000_000, night.expires)),
    )

    first = await cog.run_alerts()
    second = await cog.run_alerts()

    assert first["alerts"] == 1 and second["alerts"] == 0
    target.send.assert_awaited_once()
    description = target.send.await_args.kwargs["embeds"][0].description
    assert "Night Market" in description
    assert "1,000" in description and "1,775" in description
    marker = await AlertNotification.get(
        account_id=account.puuid, skin_uuid=alert.skin_uuid
    )
    assert marker.expires.replace(tzinfo=UTC) == datetime.fromtimestamp(
        night.expires, UTC
    )


@pytest.mark.usefixtures("database")
async def test_analytics_retention_job_deletes_only_expired_rows() -> None:
    """Verify the scheduled retention job removes old analytics and records success."""
    old = await CommandInvocation.create(command="shop", user_id=101)
    recent = await CommandInvocation.create(command="profile", user_id=101)
    await CommandInvocation.filter(id=old.id).update(
        created_at=datetime.now(UTC) - timedelta(days=91)
    )
    old_observation = await ShopOfferObservation.create(
        account_key="old-account",
        offer_type="daily",
        skin_uuid="old-skin",
        skin_name_en="Old Skin",
        offer_uuid="old-offer",
        window_expires=datetime(2025, 1, 1, tzinfo=UTC),
        base_price=100,
        final_price=100,
    )
    recent_observation = await ShopOfferObservation.create(
        account_key="recent-account",
        offer_type="daily",
        skin_uuid="recent-skin",
        skin_name_en="Recent Skin",
        offer_uuid="recent-offer",
        window_expires=datetime(2026, 1, 1, tzinfo=UTC),
        base_price=100,
        final_price=100,
    )
    await ShopOfferObservation.filter(id=old_observation.id).update(
        observed_at=datetime.now(UTC) - timedelta(days=366)
    )
    cog = TasksCog(
        SimpleNamespace(
            config=SimpleNamespace(
                user_agent_interval_minutes=15,
                alert_time_utc=utc_time(0, 0),
                log_flush_interval_seconds=10,
                analytics_retention_days=90,
                shop_stats_retention_days=365,
            )
        )
    )

    await TasksCog.analytics_retention.coro(cog)

    assert not await CommandInvocation.exists(id=old.id)
    assert await CommandInvocation.exists(id=recent.id)
    assert not await ShopOfferObservation.exists(id=old_observation.id)
    assert await ShopOfferObservation.exists(id=recent_observation.id)
    assert cog.job_health["analytics_retention"].last_success is not None


def _presence_cog(change_presence: AsyncMock) -> tuple[TasksCog, SimpleNamespace]:
    """Build a tasks cog whose only bot dependency is a presence call."""
    bot = SimpleNamespace(
        config=SimpleNamespace(
            user_agent_interval_minutes=15,
            alert_time_utc=utc_time(0, 0, 10, tzinfo=UTC),
            log_flush_interval_seconds=10,
        ),
        change_presence=change_presence,
    )
    return TasksCog(bot), bot


async def test_presence_rotation_shows_every_text_before_repeating() -> None:
    """One cycle must cover the whole list without an immediate repeat."""
    cog, bot = _presence_cog(AsyncMock())

    shown = []
    for _ in range(len(PRESENCE_TEXTS)):
        await TasksCog.rotate_presence.coro(cog)
        shown.append(bot.activity.name)
    await TasksCog.rotate_presence.coro(cog)

    assert len(set(shown)) == len(PRESENCE_TEXTS)
    assert bot.activity.name != shown[-1]


async def test_presence_rotation_survives_a_closed_gateway() -> None:
    """A reconnect must skip the tick instead of stopping the loop."""
    cog, bot = _presence_cog(
        AsyncMock(side_effect=ConnectionClosed(Mock(), shard_id=None))
    )

    await TasksCog.rotate_presence.coro(cog)

    assert isinstance(bot.activity, discord.Activity)


async def test_presence_rotation_balances_activity_types() -> None:
    """Every three ticks cover all three activity types in equal totals."""
    cog, bot = _presence_cog(AsyncMock())

    kinds = []
    for _ in range(len(PRESENCE_TEXTS)):
        await TasksCog.rotate_presence.coro(cog)
        kinds.append(bot.activity.type)

    expected = (
        discord.ActivityType.playing,
        discord.ActivityType.watching,
        discord.ActivityType.listening,
    )
    for kind in expected:
        assert kinds.count(kind) == len(PRESENCE_TEXTS) // 3
    for start in range(0, len(kinds), 3):
        assert set(kinds[start : start + 3]) == set(expected)
