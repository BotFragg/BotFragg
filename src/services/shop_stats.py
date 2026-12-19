"""Persist deduplicated storefront offer observations and learned skin prices."""

from __future__ import annotations

import contextlib
import hashlib
import hmac
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from tortoise import timezone
from tortoise.exceptions import IntegrityError

from ..models import ItemPrice, ShopOfferObservation


if TYPE_CHECKING:
    from ..models import Account
    from .shop import ShopData

DAILY_OFFER = "daily"
NIGHT_MARKET_OFFER = "night_market"


class ShopStatsService:
    """Record deduplicated storefront offers and standard observed skin prices."""

    def __init__(self, secret: str) -> None:
        """Keep the operator secret used to pseudonymize linked account IDs."""
        self._secret = secret.encode("utf-8")

    def account_key(self, puuid: str) -> str:
        """Return a stable one-way key for shop-window deduplication."""
        return hmac.new(self._secret, puuid.encode("utf-8"), hashlib.sha256).hexdigest()

    async def record(
        self,
        account: Account,
        data: ShopData,
        *,
        bundle_prices: dict[str, tuple[str, int]] | None = None,
    ) -> None:
        """Persist observed daily and Night Market offers and price changes."""
        account_key = self.account_key(account.puuid)
        rows: list[tuple[str, str, datetime, dict[str, object]]] = []
        prices: dict[str, tuple[str, int]] = {}

        for offer in data.offers:
            rows.append(
                (
                    DAILY_OFFER,
                    offer.skin.uuid,
                    _window_expires(offer.expires),
                    {
                        "skin_name_en": _english_name(
                            offer.skin.name_for("en-US"),
                            offer.skin.name,
                            offer.skin.uuid,
                        ),
                        "offer_uuid": offer.skin.offer_uuid or offer.skin.uuid,
                        "region": account.region,
                        "base_price": offer.price,
                        "final_price": offer.price,
                        "discount_percent": None,
                    },
                )
            )
            if offer.price > 0:
                prices.setdefault(offer.skin.uuid, ("skin", offer.price))

        if not data.night_market_incomplete:
            for offer in data.night_market:
                final_price = (
                    offer.discount_price
                    if offer.discount_price is not None
                    else offer.price
                )
                rows.append(
                    (
                        NIGHT_MARKET_OFFER,
                        offer.skin.uuid,
                        _window_expires(offer.expires),
                        {
                            "skin_name_en": _english_name(
                                offer.skin.name_for("en-US"),
                                offer.skin.name,
                                offer.skin.uuid,
                            ),
                            "offer_uuid": offer.skin.offer_uuid or offer.skin.uuid,
                            "region": account.region,
                            "base_price": offer.price,
                            "final_price": final_price,
                            "discount_percent": offer.discount_percent,
                        },
                    )
                )
                if offer.price > 0:
                    prices.setdefault(offer.skin.uuid, ("skin", offer.price))

        for item_uuid, (item_type, price) in (bundle_prices or {}).items():
            if price > 0:
                prices.setdefault(item_uuid, (item_type, price))

        for offer_type, skin_uuid, expires, fields in rows:
            with contextlib.suppress(IntegrityError):
                await ShopOfferObservation.get_or_create(
                    account_key=account_key,
                    offer_type=offer_type,
                    skin_uuid=skin_uuid,
                    window_expires=expires,
                    defaults=fields,
                )
        await self._record_prices(prices)

    async def _record_prices(self, prices: dict[str, tuple[str, int]]) -> None:
        """Persist only changed standard prices for observed items."""
        if not prices:
            return
        existing = {
            row.item_uuid: (row.item_type, row.price)
            for row in await ItemPrice.filter(item_uuid__in=list(prices)).all()
        }
        for item_uuid, (item_type, price) in prices.items():
            current = existing.get(item_uuid)
            if current == (item_type, price):
                continue
            if current is None:
                try:
                    await ItemPrice.create(
                        item_uuid=item_uuid, item_type=item_type, price=price
                    )
                except IntegrityError:
                    await ItemPrice.filter(item_uuid=item_uuid).update(
                        item_type=item_type,
                        price=price,
                        observed_at=timezone.now(),
                    )
            else:
                await ItemPrice.filter(item_uuid=item_uuid).update(
                    item_type=item_type,
                    price=price,
                    observed_at=timezone.now(),
                )

    async def load_prices(self) -> dict[str, int]:
        """Return all persisted standard item prices keyed by item UUID."""
        return {row.item_uuid: row.price for row in await ItemPrice.all()}


async def prune_shop_stats(cutoff: datetime, *, batch_size: int = 5000) -> int:
    """Delete storefront observations older than the cutoff and return the count."""
    removed = 0
    while True:
        ids = list(
            await ShopOfferObservation.filter(observed_at__lt=cutoff)
            .limit(batch_size)
            .values_list("id", flat=True)
        )
        if not ids:
            return removed
        deleted = await ShopOfferObservation.filter(id__in=ids).delete()
        removed += deleted
        if not deleted:
            return removed


def _window_expires(expires: int) -> datetime:
    """Convert a storefront expiry timestamp to an aware UTC datetime."""
    return datetime.fromtimestamp(expires, UTC)


def _english_name(english: str, fallback: str, identifier: str) -> str:
    """Return a bounded English skin label for public aggregate reports."""
    return (english or fallback or identifier)[:256]
