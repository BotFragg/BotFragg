"""Behavior checks for storefront observation and price persistence."""

from __future__ import annotations

import asyncio
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace as NS
from unittest.mock import AsyncMock, Mock

import pytest

from src.models import ItemPrice, ShopOfferObservation
from src.services.catalog import (
    BUDDY_ITEM_TYPE_ID,
    FLEX_ITEM_TYPE_ID,
    PLAYER_CARD_ITEM_TYPE_ID,
    PLAYER_TITLE_ITEM_TYPE_ID,
    SPRAY_ITEM_TYPE_ID,
    CatalogService,
    Skin,
)
from src.services.shop import VP_UUID, Offer, ShopData, ShopService
from src.services.shop_stats import (
    DAILY_OFFER,
    NIGHT_MARKET_OFFER,
    ShopStatsService,
    prune_shop_stats,
)


def _storefront_shop(
    raw: dict[str, object],
    *,
    skins: list[Skin],
    stats: ShopStatsService,
) -> ShopService:
    """Build a shop service with a real catalog and a fake storefront response."""
    catalog = CatalogService(NS())
    catalog.skins = {skin.uuid: skin for skin in skins}
    catalog._reindex()
    http = NS(request=AsyncMock(return_value=NS(status=200, data=raw)))
    auth = NS(auth_headers=AsyncMock(return_value={}))
    return ShopService(
        NS(use_shop_cache=True),
        http,
        auth,
        catalog,
        stats=stats,
    )


def _raw_shop(day: Skin, night: Skin, *, night_offer: str | None = None) -> dict:
    """Build a storefront response with daily and Night Market offers."""
    return {
        "SkinsPanelLayout": {
            "SingleItemOffersRemainingDurationInSeconds": 3600,
            "SingleItemOffers": [day.offer_uuid],
            "SingleItemStoreOffers": [
                {"OfferID": day.offer_uuid, "Cost": {VP_UUID: 1775}}
            ],
        },
        "BonusStore": {
            "BonusStoreRemainingDurationInSeconds": 7200,
            "BonusStoreOffers": [
                {
                    "Offer": {
                        "OfferID": night_offer or night.offer_uuid,
                        "Cost": {VP_UUID: 2175},
                    },
                    "DiscountCosts": {VP_UUID: 1305},
                    "DiscountPercent": 40,
                }
            ],
        },
    }


@pytest.mark.usefixtures("database")
async def test_shop_stats_record_english_names_and_deduplicate_windows(monkeypatch):
    """Verify offer observations keep English names and deduplicate a shop window."""
    monkeypatch.setattr("src.services.shop.time.time", lambda: 1000)
    day = Skin(
        "day-skin",
        "day-offer",
        "Day Skin",
        None,
        None,
        names={"en-US": "Day Skin", "fr-FR": "Skin du jour"},
    )
    night = Skin(
        "night-skin",
        "night-offer",
        "Night Skin",
        None,
        None,
        names={"en-US": "Night Skin", "fr-FR": "Skin de nuit"},
    )
    raw = _raw_shop(day, night)
    stats = ShopStatsService("synthetic-secret")
    shop = _storefront_shop(raw, skins=[day, night], stats=stats)
    account = NS(puuid="synthetic-puuid", region="na")

    await shop.storefront(account)
    await shop.storefront(account, use_cache=False)
    raw["SkinsPanelLayout"]["SingleItemStoreOffers"][0]["Cost"][VP_UUID] = 2000
    await shop.storefront(account, use_cache=False)

    rows = await ShopOfferObservation.all().order_by("offer_type")
    assert len(rows) == 2
    daily = next(row for row in rows if row.offer_type == DAILY_OFFER)
    assert (
        daily.account_key,
        daily.skin_uuid,
        daily.skin_name_en,
        daily.offer_uuid,
        daily.region,
        daily.base_price,
        daily.final_price,
        daily.discount_percent,
        daily.window_expires,
    ) == (
        stats.account_key("synthetic-puuid"),
        "day-skin",
        "Day Skin",
        "day-offer",
        "na",
        1775,
        1775,
        None,
        datetime.fromtimestamp(4600, UTC),
    )
    assert daily.account_key != account.puuid
    market = next(row for row in rows if row.offer_type == NIGHT_MARKET_OFFER)
    assert (
        market.skin_uuid,
        market.skin_name_en,
        market.base_price,
        market.final_price,
        market.discount_percent,
        market.window_expires,
    ) == (
        "night-skin",
        "Night Skin",
        2175,
        1305,
        40,
        datetime.fromtimestamp(8200, UTC),
    )
    assert await stats.load_prices() == {
        "day-skin": 2000,
        "night-skin": 2175,
    }
    assert day.price == 2000
    assert night.price == 2175


@pytest.mark.usefixtures("backend_database")
async def test_full_shop_checks_each_window_once_and_keeps_new_skins(monkeypatch):
    stats = ShopStatsService("synthetic-secret")
    account = NS(puuid="one", region="na")
    expiry = 4_000_000_000
    offers = [
        Offer(Skin(str(i), str(i), f"Skin {i}", None, None), 1775, expiry)
        for i in range(10)
    ]
    await stats.record(account, ShopData(offers[:1], [], [], expiry, None))
    lookup = Mock(wraps=ShopOfferObservation.filter)
    monkeypatch.setattr(ShopOfferObservation, "filter", lookup)
    await stats.record(account, ShopData(offers[:4], [], offers[4:], expiry, expiry))
    assert lookup.call_count == 2
    assert await ShopOfferObservation.all().count() == 10


@pytest.mark.usefixtures("backend_database")
async def test_shop_stats_deduplicate_countdown_drift_across_midnight(monkeypatch):
    """Repeated fetches keep one row per rotation without changing live expiries."""
    day = Skin("day-skin", "day-offer", "Day Skin", None, None)
    night = Skin("night-skin", "night-offer", "Night Skin", None, None)
    raw = _raw_shop(day, night)
    shop = _storefront_shop(
        raw, skins=[day, night], stats=ShopStatsService("synthetic-secret")
    )
    account = NS(puuid="synthetic-puuid", region="na")
    daily_reset = datetime(2026, 12, 18, tzinfo=UTC)
    market_end = datetime(2026, 12, 29, tzinfo=UTC)
    now = int(daily_reset.timestamp()) - 3600
    monkeypatch.setattr("src.services.shop.time.time", lambda: now)

    for drift in (-1, 0, 8):
        daily_expiry = int(daily_reset.timestamp()) + drift
        night_expiry = int(market_end.timestamp()) + drift
        raw["SkinsPanelLayout"]["SingleItemOffersRemainingDurationInSeconds"] = (
            daily_expiry - now
        )
        raw["BonusStore"]["BonusStoreRemainingDurationInSeconds"] = night_expiry - now
        data = await shop.storefront(account, use_cache=False)
        assert data.expires == daily_expiry
        assert data.night_market_expires == night_expiry
        now += 600

    assert await ShopOfferObservation.all().order_by("offer_type").values_list(
        "offer_type", "window_expires"
    ) == [(DAILY_OFFER, daily_reset), (NIGHT_MARKET_OFFER, market_end)]


@pytest.mark.usefixtures("backend_database")
async def test_shop_stats_recognize_existing_unrounded_expiries(monkeypatch):
    """A refresh after an upgrade must respect previously recorded offers."""
    reset = datetime(2026, 12, 29, tzinfo=UTC)
    monkeypatch.setattr("src.services.shop.time.time", lambda: reset.timestamp() - 3600)
    skin = Skin("skin", "offer", "Skin", None, None)
    raw = _raw_shop(skin, skin)
    raw["BonusStore"]["BonusStoreRemainingDurationInSeconds"] = 3600
    stats = ShopStatsService("synthetic-secret")
    shop = _storefront_shop(raw, skins=[skin], stats=stats)
    account = NS(puuid="synthetic-puuid", region="na")

    # Simulate the exact countdowns stored by the previous release.
    await shop.storefront(account)
    await ShopOfferObservation.filter(offer_type=DAILY_OFFER).update(
        window_expires=reset - timedelta(seconds=1)
    )
    await ShopOfferObservation.filter(offer_type=NIGHT_MARKET_OFFER).update(
        window_expires=reset + timedelta(seconds=8)
    )
    original_ids = (
        await ShopOfferObservation.all().order_by("id").values_list("id", flat=True)
    )
    assert len(original_ids) == 2

    await shop.storefront(account, use_cache=False)

    assert (
        await ShopOfferObservation.all().order_by("id").values_list("id", flat=True)
        == original_ids
    )


@pytest.mark.usefixtures("backend_database")
async def test_shop_stats_keep_accounts_and_rotations_separate_under_retries():
    """Concurrent requests share one offer, but later rotations count again."""
    stats = ShopStatsService("synthetic-secret")
    first = NS(puuid="first", region="na")
    second = NS(puuid="second", region="na")
    skin = Skin("skin", "offer", "Skin", None, None)
    reset = datetime(2026, 12, 18, tzinfo=UTC)
    tomorrow = reset + timedelta(days=1)
    market_end = datetime(2026, 12, 29, tzinfo=UTC)
    next_market = market_end + timedelta(days=60)

    def storefront(day, market, drift=0):
        daily_expiry = int(day.timestamp()) + drift
        night_expiry = int(market.timestamp()) + drift
        return ShopData(
            offers=[Offer(skin, 1775, daily_expiry)],
            accessory=[],
            night_market=[Offer(skin, 1775, night_expiry, 1065, 40)],
            expires=daily_expiry,
            night_market_expires=night_expiry,
        )

    await asyncio.gather(
        stats.record(first, storefront(reset, market_end, -1)),
        stats.record(first, storefront(reset, market_end, 8)),
    )
    await stats.record(second, storefront(reset, market_end))
    await stats.record(first, storefront(tomorrow, market_end, 1))
    await stats.record(first, storefront(next_market, next_market))

    for account, daily, markets in (
        (first, [reset, tomorrow, next_market], [market_end, next_market]),
        (second, [reset], [market_end]),
    ):
        rows = ShopOfferObservation.filter(account_key=stats.account_key(account.puuid))
        assert await rows.order_by("offer_type", "window_expires").values_list(
            "offer_type", "window_expires"
        ) == [(DAILY_OFFER, day) for day in daily] + [
            (NIGHT_MARKET_OFFER, end) for end in markets
        ]


@pytest.mark.usefixtures("database")
async def test_featured_bundle_item_updates_learned_prices(monkeypatch):
    """Verify bundle skin and accessory prices use base prices without discount prices."""
    monkeypatch.setattr("src.services.shop.time.time", lambda: 1000)
    bundle_skin = Skin(
        "bundle-skin",
        "bundle-offer",
        "Bundle Skin",
        None,
        None,
        names={"en-US": "Bundle Skin"},
    )
    raw = {
        "SkinsPanelLayout": {
            "SingleItemOffersRemainingDurationInSeconds": 3600,
            "SingleItemOffers": [],
        },
        "FeaturedBundle": {
            "Bundles": [
                {
                    "ID": "bundle-id",
                    "DataAssetID": "bundle-id",
                    "Items": [
                        {
                            "Item": {
                                "ItemTypeID": "skin-type",
                                "ItemID": bundle_skin.offer_uuid,
                            },
                            "BasePrice": 2175,
                            "DiscountedPrice": 1740,
                            "CurrencyID": VP_UUID,
                        },
                        {
                            "Item": {
                                "ItemTypeID": PLAYER_CARD_ITEM_TYPE_ID,
                                "ItemID": "card-id",
                            },
                            "BasePrice": 375,
                            "DiscountedPrice": 220,
                            "CurrencyID": VP_UUID,
                        },
                        {
                            "Item": {
                                "ItemTypeID": SPRAY_ITEM_TYPE_ID,
                                "ItemID": "spray-id",
                            },
                            "BasePrice": 325,
                            "CurrencyID": VP_UUID,
                        },
                        {
                            "Item": {
                                "ItemTypeID": BUDDY_ITEM_TYPE_ID,
                                "ItemID": "buddy-id",
                            },
                            "BasePrice": 475,
                            "CurrencyID": VP_UUID,
                        },
                        {
                            "Item": {
                                "ItemTypeID": FLEX_ITEM_TYPE_ID,
                                "ItemID": "flex-id",
                            },
                            "BasePrice": 500,
                            "CurrencyID": VP_UUID,
                        },
                        {
                            "Item": {
                                "ItemTypeID": PLAYER_TITLE_ITEM_TYPE_ID,
                                "ItemID": "title-id",
                            },
                            "BasePrice": 200,
                            "CurrencyID": VP_UUID,
                        },
                        {
                            "Item": {
                                "ItemTypeID": "accessory-type",
                                "ItemID": "unknown-accessory",
                            },
                            "BasePrice": 500,
                            "CurrencyID": VP_UUID,
                        },
                    ],
                }
            ]
        },
    }
    stats = ShopStatsService("synthetic-secret")
    shop = _storefront_shop(raw, skins=[bundle_skin], stats=stats)

    await shop.storefront(NS(puuid="synthetic-puuid", region="na"))

    assert await stats.load_prices() == {
        "bundle-skin": 2175,
        "card-id": 375,
        "spray-id": 325,
        "buddy-id": 475,
        "flex-id": 500,
        "title-id": 200,
    }
    assert bundle_skin.price == 2175
    assert shop.catalog._item_prices["card-id"] == 375
    assert await ShopOfferObservation.all().count() == 0
    stored = {
        row.item_uuid: (row.item_type, row.price) for row in await ItemPrice.all()
    }
    assert stored == {
        "bundle-skin": ("skin", 2175),
        "card-id": ("player_card", 375),
        "spray-id": ("spray", 325),
        "buddy-id": ("buddy", 475),
        "flex-id": ("flex", 500),
        "title-id": ("title", 200),
    }


@pytest.mark.usefixtures("database")
async def test_incomplete_night_market_is_not_recorded(monkeypatch):
    """Verify Night Market rows are skipped when the catalog could not resolve it."""
    monkeypatch.setattr("src.services.shop.time.time", lambda: 1000)
    day = Skin("day-skin", "day-offer", "Day Skin", None, None)
    night = Skin("night-skin", "night-offer", "Night Skin", None, None)
    raw = _raw_shop(day, night, night_offer="missing-night-offer")
    stats = ShopStatsService("synthetic-secret")
    shop = _storefront_shop(raw, skins=[day], stats=stats)

    await shop.storefront(NS(puuid="synthetic-puuid", region="na"))

    rows = await ShopOfferObservation.all()
    assert [(row.offer_type, row.skin_uuid) for row in rows] == [
        (DAILY_OFFER, "day-skin")
    ]
    assert await stats.load_prices() == {"day-skin": 1775}


@pytest.mark.usefixtures("database")
async def test_prune_shop_stats_deletes_only_expired_observations() -> None:
    """Retention removes old observations in batches and keeps recent rows."""
    old = [
        await ShopOfferObservation.create(
            account_key=f"old-{index}",
            offer_type=DAILY_OFFER,
            skin_uuid=f"old-skin-{index}",
            skin_name_en="Old Skin",
            offer_uuid=f"old-offer-{index}",
            window_expires=datetime(2026, 1, 1, tzinfo=UTC),
            base_price=100,
            final_price=100,
        )
        for index in range(2)
    ]
    recent = await ShopOfferObservation.create(
        account_key="recent",
        offer_type=DAILY_OFFER,
        skin_uuid="recent-skin",
        skin_name_en="Recent Skin",
        offer_uuid="recent-offer",
        window_expires=datetime(2026, 1, 2, tzinfo=UTC),
        base_price=100,
        final_price=100,
    )
    cutoff = datetime.now(UTC) - timedelta(days=365)
    await ShopOfferObservation.filter(id__in=[row.id for row in old]).update(
        observed_at=cutoff - timedelta(seconds=1)
    )

    assert await prune_shop_stats(cutoff, batch_size=1) == 2
    assert not await ShopOfferObservation.filter(
        id__in=[row.id for row in old]
    ).exists()
    assert await ShopOfferObservation.exists(id=recent.id)
