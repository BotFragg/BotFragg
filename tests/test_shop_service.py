"""Behavior and regression checks for shop service."""

from __future__ import annotations

import asyncio
import gc
import logging
import time
from types import SimpleNamespace, SimpleNamespace as NS
from unittest.mock import AsyncMock

import pytest

from src.services.auth import AuthenticationRequiredError
from src.services.catalog import (
    Accessory,
    CatalogService,
    Skin,
)
from src.services.http import HTTPFailureError, RateLimitedError
from src.services.quotas import CommandQuota, QuotaExceededError
from src.services.shop import (
    KC_UUID,
    RP_UUID,
    VP_UUID,
    AccessoryOffer,
    ShopData,
    ShopService,
    ShopUnavailableError,
)


def make_shop(raw, quotas=None):
    skin = Skin("skin", "offer", "Example skin", None, None)
    http = SimpleNamespace(
        request=AsyncMock(return_value=SimpleNamespace(status=200, data=raw))
    )
    auth = SimpleNamespace(auth_headers=AsyncMock(return_value={}))
    catalog = SimpleNamespace(get_skin=lambda _: skin, update_prices=lambda _: None)
    return ShopService(
        SimpleNamespace(use_shop_cache=True), http, auth, catalog, quotas
    )


@pytest.mark.parametrize(
    "featured", [{"Bundles": True}, {"Bundles": [{"ID": "synthetic", "Items": True}]}]
)
async def test_malformed_optional_bundles_do_not_break_daily_shop(featured):
    raw = {
        "SkinsPanelLayout": {
            "SingleItemOffersRemainingDurationInSeconds": 3600,
            "SingleItemOffers": ["offer"],
        },
        "FeaturedBundle": featured,
    }
    shop = make_shop(raw)
    data = await shop.storefront(SimpleNamespace(puuid="synthetic", region="na"))
    assert len(data.offers) == 1


@pytest.mark.parametrize("known_offer", [False, True])
async def test_incomplete_catalog_is_not_cached_as_a_complete_shop(known_offer):
    catalog = CatalogService(NS())
    first = Skin("first", "first-offer", "First", None, None)
    second = Skin("second", "second-offer", "Second", None, None)
    catalog.skins = {first.uuid: first} if known_offer else {}
    catalog._reindex()
    raw = {
        "SkinsPanelLayout": {
            "SingleItemOffersRemainingDurationInSeconds": 86400,
            "SingleItemOffers": [first.offer_uuid, second.offer_uuid],
        }
    }
    http = NS(request=AsyncMock(return_value=NS(status=200, data=raw)))
    shop = ShopService(
        NS(use_shop_cache=True),
        http,
        NS(auth_headers=AsyncMock(return_value={})),
        catalog,
    )
    account = NS(puuid="synthetic", region="na")
    with pytest.raises(ShopUnavailableError, match="catalog"):
        await shop.storefront(account)
    catalog.skins = {first.uuid: first, second.uuid: second}
    catalog._reindex()
    recovered = await shop.storefront(account)
    assert [offer.skin.uuid for offer in recovered.offers] == [first.uuid, second.uuid]
    assert http.request.await_count == 2


@pytest.mark.parametrize("duration", [0, 1, 259200])
async def test_accessory_expiry_is_separate_and_invalidates_storefront(
    monkeypatch, duration
):
    clock = [1000]
    monkeypatch.setattr("src.services.shop.time.time", lambda: clock[0])
    shop = make_shop(
        {
            "SkinsPanelLayout": {"SingleItemOffersRemainingDurationInSeconds": 3600},
            "AccessoryStore": {"AccessoryStoreRemainingDurationInSeconds": duration},
        }
    )
    account = NS(puuid="synthetic", region="na")
    first = await shop.storefront(account)
    assert first.expires == 4600
    assert first.accessory_expires == 1000 + duration
    assert first.cache_expires == min(4600, 1000 + duration)
    clock[0] = first.cache_expires
    await shop.storefront(account)
    assert shop.http.request.await_count == 2


@pytest.mark.parametrize("duration", [None, True, -1, "bad", [], float("inf")])
async def test_invalid_accessory_duration_preserves_daily_shop(monkeypatch, duration):
    monkeypatch.setattr("src.services.shop.time.time", lambda: 1000)
    shop = make_shop(
        {
            "SkinsPanelLayout": {"SingleItemOffersRemainingDurationInSeconds": 3600},
            "AccessoryStore": {"AccessoryStoreRemainingDurationInSeconds": duration},
        }
    )
    data = await shop.storefront(NS(puuid="synthetic", region="na"))
    assert data.accessory_expires is None
    assert data.expires == data.cache_expires == 4600


@pytest.mark.parametrize("duration", [0, 1])
async def test_night_market_expiry_invalidates_whole_storefront(monkeypatch, duration):
    clock = [1000]
    monkeypatch.setattr("src.services.shop.time.time", lambda: clock[0])
    raw = {
        "SkinsPanelLayout": {"SingleItemOffersRemainingDurationInSeconds": 3600},
        "BonusStore": {
            "BonusStoreRemainingDurationInSeconds": duration,
            "BonusStoreOffers": [
                {
                    "Offer": {"OfferID": "offer", "Cost": {VP_UUID: 100}},
                    "DiscountCosts": {VP_UUID: 50},
                }
            ],
        },
    }
    shop = make_shop(raw)
    account = SimpleNamespace(puuid="synthetic", region="na")
    first = await shop.storefront(account)
    clock[0] = 1002
    await shop.storefront(account)
    assert shop.http.request.await_count == 2
    assert first.night_market_expires == 1000 + duration
    assert not first.night_market_incomplete


@pytest.mark.parametrize("duration", [None, True, -1, "bad", float("inf")])
async def test_missing_night_timer_preserves_daily_and_recovers_without_cache(duration):
    raw = {
        "SkinsPanelLayout": {
            "SingleItemOffersRemainingDurationInSeconds": 3600,
            "SingleItemOffers": ["offer"],
        },
        "BonusStore": {
            "BonusStoreRemainingDurationInSeconds": duration,
            "BonusStoreOffers": [
                {
                    "Offer": {"OfferID": "offer", "Cost": {VP_UUID: 100}},
                    "DiscountCosts": {VP_UUID: 50},
                }
            ],
        },
    }
    shop = make_shop(raw)
    account = NS(puuid="synthetic", region="na")
    data = await shop.storefront(account)
    assert len(data.offers) == 1 and data.night_market_incomplete
    assert data.night_market_expires is None and account.puuid not in shop._cache
    raw["BonusStore"]["BonusStoreRemainingDurationInSeconds"] = 60
    recovered = await shop.storefront(account)
    assert len(recovered.night_market) == 1 and not recovered.night_market_incomplete
    assert shop.http.request.await_count == 2
    assert shop._cache[account.puuid] is recovered


async def test_storefront_saves_catalog_snapshot_when_prices_change() -> None:
    """Verify changed storefront prices persist the catalog snapshot."""
    skin = Skin("skin", "offer", "Example skin", None, None)
    catalog = SimpleNamespace(
        get_skin=lambda _: skin,
        update_prices=lambda _: True,
        save_snapshot=AsyncMock(),
    )
    shop = ShopService(
        SimpleNamespace(use_shop_cache=True),
        SimpleNamespace(
            request=AsyncMock(
                return_value=SimpleNamespace(
                    status=200,
                    data={
                        "SkinsPanelLayout": {
                            "SingleItemOffersRemainingDurationInSeconds": 3600,
                            "SingleItemOffers": ["offer"],
                        }
                    },
                )
            )
        ),
        SimpleNamespace(auth_headers=AsyncMock(return_value={})),
        catalog,
    )

    data = await shop.storefront(SimpleNamespace(puuid="synthetic", region="na"))

    assert len(data.offers) == 1
    catalog.save_snapshot.assert_awaited_once()


async def test_storefront_snapshot_failure_does_not_break_the_shop() -> None:
    """Verify a catalog snapshot write failure stays best-effort."""
    skin = Skin("skin", "offer", "Example skin", None, None)
    catalog = SimpleNamespace(
        get_skin=lambda _: skin,
        update_prices=lambda _: True,
        save_snapshot=AsyncMock(side_effect=OSError("synthetic disk failure")),
    )
    shop = ShopService(
        SimpleNamespace(use_shop_cache=True),
        SimpleNamespace(
            request=AsyncMock(
                return_value=SimpleNamespace(
                    status=200,
                    data={
                        "SkinsPanelLayout": {
                            "SingleItemOffersRemainingDurationInSeconds": 3600,
                            "SingleItemOffers": ["offer"],
                        }
                    },
                )
            )
        ),
        SimpleNamespace(auth_headers=AsyncMock(return_value={})),
        catalog,
    )

    data = await shop.storefront(SimpleNamespace(puuid="synthetic", region="na"))

    assert len(data.offers) == 1
    catalog.save_snapshot.assert_awaited_once()


async def test_storefront_stats_failure_does_not_break_the_shop() -> None:
    """Verify observation failures stay best-effort and never fail /shop."""
    shop = make_shop(
        {
            "SkinsPanelLayout": {
                "SingleItemOffersRemainingDurationInSeconds": 3600,
                "SingleItemOffers": ["offer"],
            }
        }
    )

    class FailingStats:
        """Simulate a statistics storage outage."""

        async def record(self, _account, _data) -> None:
            """Raise a synthetic failure for the shop service to contain."""
            raise RuntimeError("synthetic stats outage")

    shop.stats = FailingStats()
    data = await shop.storefront(NS(puuid="synthetic", region="na"))
    assert len(data.offers) == 1


@pytest.mark.parametrize("failure", ["transport", "status"])
async def test_storefront_failures_share_cooldown_and_recover(monkeypatch, failure):
    now = [2000.0]
    monkeypatch.setattr("src.services.shop.time.monotonic", lambda: now[0])
    shop = make_shop(
        {"SkinsPanelLayout": {"SingleItemOffersRemainingDurationInSeconds": 3600}}
    )
    recovered = False
    response = shop.http.request.return_value

    async def request(*args, **kwargs):
        await asyncio.sleep(0)
        if recovered:
            return response
        now[0] += 5
        if failure == "transport":
            raise HTTPFailureError("Synthetic timeout")
        return NS(status=503, data={})

    shop.http.request.side_effect = request
    account = NS(puuid="synthetic", region="na")
    results = await asyncio.gather(
        *(shop.storefront(account) for _ in range(10)), return_exceptions=True
    )
    assert all(isinstance(result, ShopUnavailableError) for result in results)
    assert shop.http.request.await_count == 1
    recovered = True
    now[0] += 29
    with pytest.raises(ShopUnavailableError):
        await shop.storefront(account)
    assert shop.http.request.await_count == 1
    now[0] += 1
    data = await shop.storefront(account)
    assert await shop.storefront(account) is data
    assert shop.http.request.await_count == 2


async def test_storefront_rate_limit_keeps_original_retry_delay():
    shop = make_shop({})
    limit = RateLimitedError(5)
    shop.http.request.side_effect = [limit, NS(status=200, data={})]
    account = NS(puuid="synthetic", region="na")
    with pytest.raises(ShopUnavailableError) as error:
        await shop.storefront(account)
    assert error.value.__cause__ is limit
    with pytest.raises(ShopUnavailableError):
        await shop.storefront(account)
    assert shop.http.request.await_count == 2


async def test_storefront_new_login_and_other_accounts_bypass_failed_attempt():
    shop = make_shop({})
    shop.http.request.side_effect = HTTPFailureError("Synthetic timeout")
    account = NS(puuid="first", region="na")
    with pytest.raises(ShopUnavailableError):
        await shop.storefront(account)
    with pytest.raises(ShopUnavailableError):
        await shop.storefront(NS(puuid="second", region="na"))
    assert shop.http.request.await_count == 2
    shop.auth.auth_headers.return_value = {"Authorization": "Bearer synthetic-new"}
    with pytest.raises(ShopUnavailableError):
        await shop.storefront(account)
    assert shop.http.request.await_count == 3
    await shop.clear_cached_storefront(account.puuid)
    with pytest.raises(ShopUnavailableError):
        await shop.storefront(account)
    assert shop.http.request.await_count == 4


async def test_incomplete_night_market_preserves_daily_and_recovers_without_cache_expiry():
    day = Skin("day", "day-offer", "Day", None, None)
    night = Skin("night", "night-offer", "Night", None, None)
    catalog = CatalogService(NS())
    catalog.skins = {day.uuid: day}
    catalog._reindex()
    shop = make_shop(
        {
            "SkinsPanelLayout": {
                "SingleItemOffersRemainingDurationInSeconds": 86400,
                "SingleItemOffers": [day.offer_uuid],
            },
            "BonusStore": {
                "BonusStoreRemainingDurationInSeconds": 3600,
                "BonusStoreOffers": [
                    {
                        "Offer": {"OfferID": night.offer_uuid, "Cost": {VP_UUID: 100}},
                        "DiscountCosts": {VP_UUID: 50},
                        "DiscountPercent": 50,
                    }
                ],
            },
        }
    )
    shop.catalog = catalog
    account = NS(puuid="synthetic", region="na")
    first = await shop.storefront(account)
    assert len(first.offers) == 1 and first.night_market_incomplete
    catalog.skins[night.uuid] = night
    catalog._reindex()
    recovered = await shop.storefront(account)
    assert not recovered.night_market_incomplete and len(recovered.night_market) == 1
    assert shop.http.request.await_count == 2


@pytest.mark.asyncio
@pytest.mark.parametrize("optional", ["BonusStore", "AccessoryStore"])
async def test_malformed_optional_shop_panels_are_normalized(optional):
    raw = {
        "SkinsPanelLayout": {"SingleItemOffersRemainingDurationInSeconds": 3600},
        optional: ["bad-shape"],
    }
    service = ShopService(
        NS(use_shop_cache=False),
        NS(request=AsyncMock(return_value=NS(status=200, data=raw))),
        NS(auth_headers=AsyncMock(return_value={})),
        NS(get_skin=lambda _: None, update_prices=lambda _: None),
    )
    try:
        result = await service.storefront(NS(puuid="synthetic", region="na"))
        assert result.offers == []
    except ShopUnavailableError:
        pass  # A controlled service-unavailable result is also acceptable.


@pytest.mark.parametrize("bad", [True, "bad", [None], {"Offer": True}, float("inf")])
async def test_malformed_shop_children_preserve_valid_siblings(bad):
    skin = Skin("skin", "offer", "Skin", None, None, price=100)
    catalog = CatalogService(NS())
    catalog.skins = {skin.uuid: skin}
    catalog._reindex()
    catalog.accessory = AsyncMock(return_value=Accessory("Accessory", None))
    raw = {
        "SkinsPanelLayout": {
            "SingleItemOffersRemainingDurationInSeconds": 3600,
            "SingleItemOffers": ["offer"],
            "SingleItemStoreOffers": [
                bad,
                {"OfferID": "offer", "Cost": {VP_UUID: bad}},
                {"Offer": {"OfferID": "offer", "Cost": {VP_UUID: 125}}},
            ],
        },
        "BonusStore": {
            "BonusStoreRemainingDurationInSeconds": bad,
            "BonusStoreOffers": [
                bad,
                {"Offer": bad},
                {
                    "Offer": {"OfferID": "offer", "Cost": {VP_UUID: bad}},
                    "DiscountCosts": {VP_UUID: bad},
                    "DiscountPercent": bad,
                },
                {
                    "Offer": {"OfferID": "offer", "Cost": {VP_UUID: 100}},
                    "DiscountCosts": {VP_UUID: 50},
                    "DiscountPercent": 50,
                },
            ],
        },
        "AccessoryStore": {
            "AccessoryStoreOffers": [
                bad,
                {"Offer": bad},
                {"Offer": {"Cost": bad, "Rewards": bad}},
                {
                    "Offer": {
                        "Cost": {KC_UUID: 500},
                        "Rewards": [
                            bad,
                            {
                                "ItemTypeID": "type",
                                "ItemID": "accessory",
                            },
                        ],
                    }
                },
            ]
        },
    }
    shop = ShopService(
        NS(use_shop_cache=False),
        NS(request=AsyncMock(return_value=NS(status=200, data=raw))),
        NS(auth_headers=AsyncMock(return_value={})),
        catalog,
    )
    data = await shop.storefront(NS(puuid="synthetic", region="na"))
    assert data.offers[0].price == 125 and skin.price == 125
    assert data.night_market[-1].discount_price == 50
    assert [offer.price for offer in await shop.accessory_offers(data)] == [500]


@pytest.mark.parametrize(
    "panel",
    [
        True,
        {"SingleItemOffersRemainingDurationInSeconds": "bad"},
        {"SingleItemOffersRemainingDurationInSeconds": 3600, "SingleItemOffers": True},
    ],
)
async def test_malformed_required_shop_data_is_unavailable(panel):
    shop = ShopService(
        NS(use_shop_cache=False),
        NS(
            request=AsyncMock(
                return_value=NS(status=200, data={"SkinsPanelLayout": panel})
            )
        ),
        NS(auth_headers=AsyncMock(return_value={})),
        NS(),
    )
    with pytest.raises(ShopUnavailableError):
        await shop.storefront(NS(puuid="synthetic", region="na"))


@pytest.mark.parametrize("balances", [True, {VP_UUID: "bad"}, {VP_UUID: float("inf")}])
async def test_malformed_wallet_is_unavailable(balances):
    shop = ShopService(
        NS(),
        NS(request=AsyncMock(return_value=NS(status=200, data={"Balances": balances}))),
        NS(auth_headers=AsyncMock(return_value={})),
        NS(),
    )
    with pytest.raises(ShopUnavailableError):
        await shop.wallet(NS(puuid="synthetic", region="na"))


async def test_marked_account_cannot_use_a_cached_shop():
    service = make_shop({})
    account = NS(puuid="marked", expiry_notice_sent=True)
    service._cache[account.puuid] = ShopData([], [], [], 4_000_000_000, None)
    with pytest.raises(AuthenticationRequiredError):
        await service.storefront(account)
    service.auth.auth_headers.assert_not_awaited()
    service.http.request.assert_not_awaited()


async def test_cached_shop_is_served_during_auth_outage() -> None:
    """Verify that an unexpired storefront is served when Riot auth is unavailable."""

    class LoggedOutAuth:
        """Simulate missing credentials so a cached storefront must be used."""

        async def auth_headers(self, account):
            """Fail the way an expired or unrefreshable token does."""
            raise AuthenticationRequiredError("Riot login is required")

    service = ShopService(
        SimpleNamespace(use_shop_cache=True), None, LoggedOutAuth(), None
    )
    cached = ShopData([], [], [], 2_000_000_000, None)
    service._cache["account"] = cached

    assert await service.storefront(SimpleNamespace(puuid="account")) is cached


async def test_expired_shop_cache_entry_is_removed_when_refetch_fails() -> None:
    """Verify that expired shop cache entry is removed when refetch fails."""

    class Auth:
        """Stub authentication with controlled Riot credentials and login outcomes for service tests."""

        async def auth_headers(self, _account) -> dict[str, str]:
            """Return the test authorization headers for the fake account."""
            return {}

    service = ShopService(SimpleNamespace(use_shop_cache=True), None, Auth(), None)
    account = SimpleNamespace(puuid="expired-shop")
    service._cache[account.puuid] = ShopData([], [], [], int(time.time()) - 1, None)

    async def fail_fetch(_account, _headers):
        """Raise the configured failure on a storefront fetch."""
        await asyncio.sleep(0)
        raise ShopUnavailableError("Riot is unavailable")

    service._fetch_storefront = fail_fetch

    with pytest.raises(ShopUnavailableError):
        await service.storefront(account)

    assert account.puuid not in service._cache


async def test_featured_bundle_cache_expiry_does_not_change_daily_expiry() -> None:
    """Verify a bundle expiry refreshes cached data while daily expiry stays intact."""

    class Auth:
        """Provide fake Riot credentials for the storefront request."""

        async def auth_headers(self, _account) -> dict[str, str]:
            """Return fake authorization headers."""
            return {}

    service = ShopService(SimpleNamespace(use_shop_cache=True), None, Auth(), None)
    account = SimpleNamespace(puuid="early-bundle-expiry")
    now = int(time.time())
    stale = ShopData([], [], [], now + 3600, None, cache_expires=now - 1)
    fresh = ShopData([], [], [], now + 3600, None, cache_expires=now + 600)
    service._cache[account.puuid] = stale
    fetches = 0

    async def fetch(_account, _headers):
        """Replace the stale cache entry with the freshly fetched shop."""
        await asyncio.sleep(0)
        nonlocal fetches
        fetches += 1
        service._cache[account.puuid] = fresh
        return fresh

    service._fetch_storefront = fetch
    result = await service.storefront(account)
    assert result is fresh
    assert fetches == 1
    assert result.expires == now + 3600
    assert result.cache_expires < result.expires


async def test_fresh_daily_lookup_replaces_the_command_cache():
    raw = {"SkinsPanelLayout": {"SingleItemOffersRemainingDurationInSeconds": 3600}}
    shop = make_shop(raw)
    account = NS(puuid="daily", region="na")
    before = await shop.storefront(account)
    fresh = await shop.storefront(account, use_cache=False)
    assert fresh is not before
    assert await shop.storefront(account) is fresh
    assert shop.http.request.await_count == 2


async def test_cache_logs_distinguish_bypass_from_miss(caplog) -> None:
    """An intentional cache bypass must not be logged as a cache miss."""
    raw = {"SkinsPanelLayout": {"SingleItemOffersRemainingDurationInSeconds": 3600}}
    shop = make_shop(raw)
    account = NS(puuid="cache-logs", region="na")

    with caplog.at_level(logging.INFO):
        await shop.storefront(account, use_cache=False)
    assert "Shop cache bypass" in caplog.text
    assert "Shop cache miss" not in caplog.text

    caplog.clear()
    shop._cache.clear()
    with caplog.at_level(logging.INFO):
        await shop.storefront(account)
    assert "Shop cache miss" in caplog.text


async def test_cached_storefront_does_not_consume_quota() -> None:
    """A positive cache hit is served even when the user's quota is full."""
    raw = {"SkinsPanelLayout": {"SingleItemOffersRemainingDurationInSeconds": 3600}}
    quota = CommandQuota()
    shop = make_shop(raw, quota)
    account = NS(puuid="cached-quota", region="na")

    first = await shop.storefront(account, quota_user_id=1)
    for _ in range(14):
        quota.record(1, "storefront")
    assert quota.retry_after(1, "storefront") is not None

    assert await shop.storefront(account, quota_user_id=1) is first


async def test_cache_miss_consumes_the_storefront_quota() -> None:
    """The sixteenth user-initiated cache miss is blocked with a positive wait."""
    raw = {"SkinsPanelLayout": {"SingleItemOffersRemainingDurationInSeconds": 3600}}
    quota = CommandQuota()
    shop = make_shop(raw, quota)
    await shop.storefront(NS(puuid="first-miss", region="na"), quota_user_id=1)
    for _ in range(14):
        quota.record(1, "storefront")

    with pytest.raises(QuotaExceededError) as error:
        await shop.storefront(NS(puuid="sixteenth-miss", region="na"), quota_user_id=1)

    assert error.value.retry_after > 0
    assert shop.auth.auth_headers.await_count == 2


async def test_storefront_retry_cooldown_does_not_consume_quota() -> None:
    """A retry blocked by the failure cooldown must not spend a quota event."""
    quota = CommandQuota()
    shop = make_shop({}, quota)
    shop.http.request.side_effect = HTTPFailureError("Synthetic timeout")
    account = NS(puuid="retry-quota-account", region="na")
    for _ in range(14):
        quota.record(1, "storefront")

    with pytest.raises(ShopUnavailableError):
        await shop.storefront(account, quota_user_id=1)
    assert quota.retry_after(1, "storefront") is not None

    with pytest.raises(ShopUnavailableError):
        await shop.storefront(account, quota_user_id=1)
    assert shop.http.request.await_count == 1


async def test_background_storefront_fetch_ignores_user_quota() -> None:
    """A fetch without a quota user id stays exempt from user limits."""
    raw = {"SkinsPanelLayout": {"SingleItemOffersRemainingDurationInSeconds": 3600}}
    quota = CommandQuota()
    for _ in range(15):
        quota.record(1, "storefront")
    shop = make_shop(raw, quota)

    data = await shop.storefront(NS(puuid="background", region="na"))

    assert data.offers == []


async def test_shop_service_resolves_accessory_offer_data() -> None:
    """Verify that shop service resolves accessory offer data."""
    item = Accessory("Buddy", "https://example.com/buddy.png", "Limited edition")

    class Catalog:
        """Provide controlled accessory metadata for storefront offer normalization."""

        async def accessory(self, item_type: str, item_id: str) -> Accessory | None:
            """Return the configured catalog accessory fixture."""
            if (item_type, item_id) == ("buddy", "buddy-id"):
                return item
            return None

    service = ShopService(SimpleNamespace(use_shop_cache=True), None, None, Catalog())
    data = ShopData(
        offers=[],
        accessory=[
            {
                "Offer": {
                    "Cost": {KC_UUID: "1500"},
                    "Rewards": [
                        {"ItemTypeID": "buddy", "ItemID": "buddy-id"},
                        {"ItemTypeID": "unknown", "ItemID": "missing"},
                    ],
                }
            }
        ],
        night_market=[],
        expires=4_000_000_000,
        night_market_expires=None,
    )

    assert await service.accessory_offers(data) == [AccessoryOffer(item, 1500)]


async def test_featured_bundles_keep_prices_account_scoped_and_malformed_data_safe() -> (
    None
):
    """Verify bundle data is normalized, isolated by account, and optional-safe."""

    class Auth:
        """Return fake Riot credentials for storefront parsing."""

        async def auth_headers(self, _account) -> dict[str, str]:
            """Return fake credentials for the storefront request."""
            return {}

    class HTTP:
        """Provide account-specific featured bundle fixtures."""

        async def request(self, _method: str, url: str, **_kwargs):
            """Return account-specific bundles or a malformed optional section."""
            account_id = url.rsplit("/", 1)[-1]
            featured = (
                {
                    "BundlesRemainingDurationInSeconds": 300,
                    "Bundles": [
                        {
                            "ID": f"offer-{account_id}",
                            "DataAssetID": "catalog-bundle",
                            "CurrencyID": VP_UUID,
                            "Items": [
                                {
                                    "Item": {
                                        "ItemTypeID": "weapon-skin",
                                        "ItemID": f"skin-{account_id}",
                                        "Amount": 2,
                                    },
                                    "CurrencyID": VP_UUID,
                                    "BasePrice": 100,
                                    "DiscountedPrice": 50,
                                },
                                {
                                    "Item": {
                                        "ItemTypeID": "weapon-skin",
                                        "ItemID": "non-vp-item",
                                    },
                                    "CurrencyID": KC_UUID,
                                    "BasePrice": 100,
                                    "DiscountedPrice": 10,
                                },
                            ],
                            "TotalBaseCost": 1000
                            if account_id == "bundle-account-one"
                            else 2000,
                            "TotalDiscountedCost": 500
                            if account_id == "bundle-account-one"
                            else 1500,
                            "TotalDiscountPercent": 50,
                            "DurationRemainingInSeconds": 600,
                        }
                    ],
                }
                if account_id != "bundle-account-malformed"
                else {"Bundles": [None, {"ID": "broken", "Items": "invalid"}]}
            )
            if account_id == "bundle-account-absent":
                featured = None
            return SimpleNamespace(
                status=200,
                data={
                    "SkinsPanelLayout": {
                        "SingleItemOffersRemainingDurationInSeconds": 3600,
                        "SingleItemOffers": [],
                    },
                    "FeaturedBundle": featured,
                },
            )

    service = ShopService(
        SimpleNamespace(use_shop_cache=True),
        HTTP(),
        Auth(),
        SimpleNamespace(
            get_skin=lambda _uuid: None, update_prices=lambda _offers: None
        ),
    )
    first = await service.storefront(
        SimpleNamespace(puuid="bundle-account-one", region="na")
    )
    second = await service.storefront(
        SimpleNamespace(puuid="bundle-account-two", region="na")
    )
    malformed = await service.storefront(
        SimpleNamespace(puuid="bundle-account-malformed", region="na")
    )
    absent = await service.storefront(
        SimpleNamespace(puuid="bundle-account-absent", region="na")
    )

    assert first.featured_bundles[0].total_discounted_cost == 500
    assert second.featured_bundles[0].total_discounted_cost == 1500
    assert first.featured_bundles[0].items[0].item_id == "skin-bundle-account-one"
    assert first.featured_bundles[0].items[0].amount == 2
    assert first.featured_bundles[0].items[0].discounted_price == 50
    assert first.featured_bundles[0].items[1].base_price is None
    assert first.featured_bundles[0].expires <= first.expires
    assert first.cache_expires == first.featured_bundles[0].expires
    assert malformed.featured_bundles[0].items == []
    assert malformed.featured_bundles[0].total_base_cost is None
    assert absent.featured_bundles == []


async def test_shop_wallet_normalizes_transient_http_failures() -> None:
    """Verify that shop wallet normalizes transient HTTP failures."""

    class Auth:
        """Stub authentication with controlled Riot credentials and login outcomes for service tests."""

        async def auth_headers(self, _account) -> dict[str, str]:
            """Return the test authorization headers for the fake account."""
            return {}

    class FailingHTTP:
        """Return controlled Riot API failures for retry and authentication-state assertions."""

        async def request(self, *args, **kwargs):
            """Record request arguments and return the configured HTTP response."""
            raise HTTPFailureError("transport unavailable")

    service = ShopService(SimpleNamespace(), FailingHTTP(), Auth(), None)

    with pytest.raises(ShopUnavailableError):
        await service.wallet(SimpleNamespace(puuid="wallet-http", region="na"))


async def test_shop_wallet_repairs_rejected_claims_once() -> None:
    """Verify that wallet refreshes credentials once when Riot rejects the claims."""

    class Auth:
        """Stub authentication that records the forced refresh."""

        def __init__(self) -> None:
            self.ensure = AsyncMock(
                return_value=SimpleNamespace(
                    success=True,
                    account=SimpleNamespace(puuid="wallet-claims", region="na"),
                )
            )
            self.auth_headers = AsyncMock(
                side_effect=[
                    {"Authorization": "Bearer old"},
                    {"Authorization": "Bearer new"},
                ]
            )

    class HTTP:
        """Return BAD_CLAIMS once, then a valid wallet."""

        def __init__(self) -> None:
            self.headers: list[dict[str, str]] = []

        async def request(self, _method, _url, *, headers, **_kwargs):
            """Record the headers and return the configured wallet response."""
            self.headers.append(headers)
            if len(self.headers) == 1:
                return SimpleNamespace(status=400, data={"errorCode": "BAD_CLAIMS"})
            return SimpleNamespace(
                status=200,
                data={"Balances": {VP_UUID: 10, RP_UUID: 20, KC_UUID: 30}},
            )

    auth, http = Auth(), HTTP()
    service = ShopService(SimpleNamespace(), http, auth, None)

    result = await service.wallet(SimpleNamespace(puuid="wallet-claims", region="na"))

    assert result == {"vp": 10, "rp": 20, "kc": 30}
    assert http.headers == [
        {"Authorization": "Bearer old"},
        {"Authorization": "Bearer new"},
    ]
    auth.ensure.assert_awaited_once_with(
        SimpleNamespace(puuid="wallet-claims", region="na"), force=True
    )


async def test_concurrent_storefront_requests_share_one_fetch() -> None:
    """Verify that concurrent storefront requests share one fetch."""

    class Auth:
        """Stub authentication with controlled Riot credentials and login outcomes for service tests."""

        async def auth_headers(self, _account) -> dict[str, str]:
            """Return the test authorization headers for the fake account."""
            return {}

    service = ShopService(
        SimpleNamespace(use_shop_cache=True),
        SimpleNamespace(),
        Auth(),
        SimpleNamespace(),
    )
    account = SimpleNamespace(puuid="shop-race")
    data = SimpleNamespace(expires=time.time() + 60)
    fetches = 0

    async def fetch(_account, _headers) -> SimpleNamespace:
        """Return the configured result from the fake query or HTTP client."""
        nonlocal fetches
        fetches += 1
        await asyncio.sleep(0.01)
        service._cache[account.puuid] = data
        return data

    service._fetch_storefront = fetch
    results = await asyncio.gather(
        service.storefront(account),
        service.storefront(account),
    )

    assert fetches == 1
    assert results == [data, data]


async def test_shop_service_releases_idle_account_locks() -> None:
    """Verify that shop service releases idle account locks."""

    class Auth:
        """Stub authentication with controlled Riot credentials and login outcomes for service tests."""

        async def auth_headers(self, _account) -> dict[str, str]:
            """Return the test authorization headers for the fake account."""
            return {}

    service = ShopService(SimpleNamespace(use_shop_cache=True), None, Auth(), None)
    account = SimpleNamespace(puuid="shop-lock")

    async def fetch(_account, _headers) -> SimpleNamespace:
        """Return the configured result from the fake query or HTTP client."""
        await asyncio.sleep(0)
        return SimpleNamespace(expires=time.time() + 60)

    service._fetch_storefront = fetch

    await service.storefront(account)
    gc.collect()

    assert account.puuid not in service._locks
