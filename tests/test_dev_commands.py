"""Tests for the owner-only dev commands, shop cache clearing, and read marker."""

from __future__ import annotations

import asyncio
import importlib
from datetime import UTC, datetime
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

import discord
import pytest
from tortoise.exceptions import DBConnectionError, IntegrityError

from src.cogs.dev import DevCog
from src.localization import BotFraggTranslator
from src.models import (
    Account,
    DevAnnouncement,
    DevAnnouncementRead,
    DevMaintenance,
    ModerationEvent,
    ModerationPattern,
    ModerationTarget,
    User,
)
from src.services.dev_notices import DevNotices
from src.services.moderation import ModerationService
from src.services.shop import ShopService
from tests.helpers import (
    TEST_TRANSLATOR,
    RecordingFollowup,
    RecordingResponse,
    _localized_interaction,
    _text,
    _user,
)


class _Recorder(BotFraggTranslator):
    """Record translated messages with their formatting arguments."""

    def __init__(self) -> None:
        """Start with no recorded calls."""
        super().__init__()
        self.calls: list[tuple[str, dict[str, object]]] = []

    def text(
        self, locale: discord.Locale | str | None, key: str, **arguments: object
    ) -> str:
        """Record one formatting request and keep the real fallback text."""
        self.calls.append((key, arguments))
        return super().text(locale, key, **arguments)


def _bot(**attributes: object) -> SimpleNamespace:
    """Build a fake bot with owner authorization and component registration."""
    handlers: dict[str, object] = {}
    values: dict[str, object] = {
        "translator": TEST_TRANSLATOR,
        "is_owner": AsyncMock(return_value=True),
        "component_handlers": handlers,
        "owner_id": None,
        "owner_ids": set(),
        "config": SimpleNamespace(support_url=None),
        "get_user": Mock(return_value=None),
        "fetch_user": AsyncMock(
            return_value=SimpleNamespace(locale=None, send=AsyncMock())
        ),
        "moderation": SimpleNamespace(
            is_banned=Mock(return_value=False),
            is_pattern_banned=Mock(return_value=False),
            ban=AsyncMock(return_value=(True, 1)),
            unban=AsyncMock(return_value=(True, 1)),
            ban_count=AsyncMock(return_value=0),
            latest_ban=AsyncMock(return_value=None),
            ban_pattern=AsyncMock(return_value=True),
            unban_pattern=AsyncMock(return_value=True),
        ),
    }
    values.update(attributes)
    bot = SimpleNamespace(**values)
    bot.register_component = handlers.__setitem__
    if "dev_notices" not in values:
        bot.dev_notices = DevNotices(bot)
    return bot


def _interaction(
    *, user_id: int = 1, translator: BotFraggTranslator = TEST_TRANSLATOR
) -> tuple[SimpleNamespace, RecordingResponse, RecordingFollowup]:
    """Build a fake interaction with recording response paths."""
    response = RecordingResponse()
    followup = RecordingFollowup()
    interaction = _localized_interaction(
        user=_user(user_id),
        response=response,
        followup=followup,
        client=SimpleNamespace(translator=translator),
    )
    return interaction, response, followup


async def test_clear_all_cached_storefronts_empties_the_snapshot() -> None:
    """Verify every cached or retry-tracked account is cleared and counted."""
    shop = ShopService(Mock(), Mock(), Mock(), Mock())
    shop._cache = {"a": Mock(), "b": Mock()}
    shop._retry_at = {"b": (503, 10.0), "c": (429, 20.0)}

    cleared = await shop.clear_all_cached_storefronts()

    assert cleared == 3
    assert shop._cache == {}
    assert shop._retry_at == {}


def test_dev_group_exposes_the_owner_commands() -> None:
    """Verify the group command names and owner-only extras."""
    names = {command.name for command in DevCog.dev.commands}

    assert names == {"maintenance", "announce", "sync-cache", "inspect", "ban", "unban"}
    assert all(
        command.extras == {"owner_only": True} for command in DevCog.dev.commands
    )


@pytest.mark.parametrize(
    ("attribute", "arguments"),
    [
        ("maintenance", (True, None)),
        ("announce", ("hello",)),
        ("sync_cache", ()),
        ("inspect", ("user", "123")),
        ("ban", ("user", "123")),
        ("unban", ("user", "123")),
    ],
)
async def test_dev_commands_reject_non_owners(
    attribute: str, arguments: tuple[object, ...]
) -> None:
    """Verify a non-owner is rejected before any work happens."""
    bot = _bot(is_owner=AsyncMock(return_value=False))
    cog = DevCog(bot)
    interaction, response, followup = _interaction()

    await getattr(DevCog, attribute).callback(cog, interaction, *arguments)

    sent = response.sent[0]
    assert sent["ephemeral"] is True
    assert sent["embed"].description == _text("staff-owner-only")
    assert response.deferred == []
    assert followup.sent == []


@pytest.mark.usefixtures("database")
async def test_maintenance_writes_and_reports_the_enabled_state() -> None:
    """Verify maintenance persists the reason and replies with the enabled embed."""
    notices = DevNotices(_bot())
    cog = DevCog(_bot(dev_notices=notices))
    interaction, response, _ = _interaction(user_id=7)

    await DevCog.maintenance.callback(cog, interaction, True, "Upgrading services")

    row = await DevMaintenance.get(id=1)
    assert (row.enabled, row.reason, row.updated_by) == (
        True,
        "Upgrading services",
        7,
    )
    sent = response.sent[0]
    assert sent["ephemeral"] is True
    assert sent["embed"].title == _text("dev-maintenance-title")
    assert sent["embed"].description == _text("dev-maintenance-enabled")
    assert [(field.name, field.value) for field in sent["embed"].fields] == [
        (
            _text("dev-maintenance-reason"),
            "Upgrading services",
        )
    ]


@pytest.mark.usefixtures("database")
async def test_maintenance_disable_reports_the_disabled_state() -> None:
    """Verify disabling clears the stored reason and reports the disabled embed."""
    notices = DevNotices(_bot())
    await notices.set_maintenance(enabled=True, reason="stale", updated_by=1)
    cog = DevCog(_bot(dev_notices=notices))
    interaction, response, _ = _interaction()

    await DevCog.maintenance.callback(cog, interaction, False, "stale")

    row = await DevMaintenance.get(id=1)
    assert (row.enabled, row.reason) == (False, None)
    sent = response.sent[0]
    assert sent["embed"].description == _text("dev-maintenance-disabled")
    assert sent["embed"].fields == []


@pytest.mark.usefixtures("database")
async def test_maintenance_write_failure_replies_with_a_private_error() -> None:
    """Verify a failed maintenance write is reported without changing the row."""
    notices = DevNotices(_bot())

    async def fail(**_kwargs: object) -> None:
        await asyncio.sleep(0)
        raise DBConnectionError("synthetic database failure")

    notices.set_maintenance = fail  # type: ignore[method-assign]
    cog = DevCog(_bot(dev_notices=notices))
    interaction, response, _ = _interaction()

    await DevCog.maintenance.callback(cog, interaction, True, None)

    sent = response.sent[0]
    assert sent["ephemeral"] is True
    assert sent["embed"].description == _text("dev-write-failed")
    assert await DevMaintenance.filter().count() == 0


@pytest.mark.usefixtures("database")
async def test_announce_publishes_and_reports_the_announcement_id() -> None:
    """Verify announce inserts a row and replies with its identifier."""
    recorder = _Recorder()
    notices = DevNotices(_bot())
    cog = DevCog(_bot(dev_notices=notices))
    interaction, response, _ = _interaction(user_id=9, translator=recorder)

    await DevCog.announce.callback(cog, interaction, "Scheduled maintenance")

    announcement = await DevAnnouncement.get()
    assert (announcement.message, announcement.created_by) == (
        "Scheduled maintenance",
        9,
    )
    assert notices._latest_announcement is not None
    assert notices._latest_announcement.id == announcement.id
    assert response.sent[0]["ephemeral"] is True
    assert (
        "dev-announcement-published",
        {"id": announcement.id},
    ) in recorder.calls


@pytest.mark.usefixtures("database")
async def test_announce_write_failure_replies_with_a_private_error(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify a failed publish is reported without inserting a row."""
    notices = DevNotices(_bot())

    async def fail(**_kwargs: object) -> None:
        await asyncio.sleep(0)
        raise DBConnectionError("synthetic database failure")

    monkeypatch.setattr(DevAnnouncement, "create", fail)
    cog = DevCog(_bot(dev_notices=notices))
    interaction, response, _ = _interaction()

    await DevCog.announce.callback(cog, interaction, "notice")

    assert response.sent[0]["embed"].description == _text("dev-write-failed")
    assert await DevAnnouncement.filter().count() == 0


async def test_sync_cache_refreshes_the_catalog_and_reports_counts(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify sync-cache times the refresh and reports every cleared account."""
    recorder = _Recorder()
    catalog = SimpleNamespace(
        refresh=AsyncMock(),
        skins={"a": Mock(), "b": Mock()},
        bundles={"x": Mock()},
    )
    shop = SimpleNamespace(clear_all_cached_storefronts=AsyncMock(return_value=3))
    cog = DevCog(_bot(catalog=catalog, shop=shop))
    interaction, response, followup = _interaction(translator=recorder)
    times = iter([100.0, 101.5])
    monkeypatch.setattr("src.cogs.dev.monotonic", lambda: next(times))

    await DevCog.sync_cache.callback(cog, interaction)

    catalog.refresh.assert_awaited_once_with()
    shop.clear_all_cached_storefronts.assert_awaited_once_with()
    assert response.deferred == [{"thinking": True, "ephemeral": True}]
    assert followup.sent[0]["ephemeral"] is True
    assert (
        "dev-sync-complete",
        {"skins": 2, "bundles": 1, "accounts": 3, "seconds": "1.5"},
    ) in recorder.calls


async def test_sync_cache_failure_reports_a_private_error() -> None:
    """Verify a catalog failure surfaces privately and skips the cache clear."""
    catalog = SimpleNamespace(
        refresh=AsyncMock(side_effect=RuntimeError("catalog unavailable")),
        skins={},
        bundles={},
    )
    shop = SimpleNamespace(clear_all_cached_storefronts=AsyncMock())
    cog = DevCog(_bot(catalog=catalog, shop=shop))
    interaction, _, followup = _interaction()

    await DevCog.sync_cache.callback(cog, interaction)

    shop.clear_all_cached_storefronts.assert_not_awaited()
    sent = followup.sent[0]
    assert sent["ephemeral"] is True
    assert sent["embed"].description == _text("error-command-failed")


async def test_inspect_user_uses_cached_guild_membership(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify user inspection renders retained stats and labels the cached count."""
    user_id = 123

    class Guild:
        """Represent a guild with a configured cached member and owner."""

        def __init__(self, member_id: int | None, owner_id: int = 1) -> None:
            """Configure member lookup and server ownership results."""
            self.member_id = member_id
            self.owner_id = owner_id

        def get_member(self, requested_id: int) -> object | None:
            """Return the configured cached member when IDs match."""
            return object() if self.member_id == requested_id else None

    class User:
        """Supply the Discord user fields shown by the diagnostic embed."""

        id = user_id
        display_avatar = SimpleNamespace(url="https://example.com/avatar.png")

        def __str__(self) -> str:
            """Return a stable username for the output assertion."""
            return "Player#0001"

    async def command_stats(**_filters: object) -> tuple[int, str]:
        """Return stable command analytics."""
        await asyncio.sleep(0)
        return 5, "/shop"

    monkeypatch.setattr("src.cogs.dev.command_stats", command_stats)
    bot = _bot(
        get_user=Mock(return_value=User()),
        guilds=[Guild(None, owner_id=user_id), Guild(user_id), Guild(None)],
    )
    cog = DevCog(bot)
    interaction, _, followup = _interaction()

    await DevCog.inspect.callback(cog, interaction, "user", str(user_id))

    card = followup.sent[0]["embed"]
    assert "**Shared servers (cached; may be incomplete):** 2" in card.description
    assert "**Owned servers:** 1" in card.description
    assert "**Commands used (retained):** 5" in card.description
    assert "**Most used command:** /shop" in card.description
    assert followup.sent[0]["ephemeral"] is True


async def test_inspect_user_falls_back_to_fetching(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify an uncached user is fetched when it is available."""

    async def command_stats(**_filters: object) -> tuple[int, None]:
        """Return empty command analytics."""
        await asyncio.sleep(0)
        return 0, None

    monkeypatch.setattr("src.cogs.dev.command_stats", command_stats)

    class User:
        """Supply the Discord user fields shown by the diagnostic embed."""

        id = 321
        display_avatar = SimpleNamespace(url="https://example.com/avatar.png")

        def __str__(self) -> str:
            """Return a stable username for the output assertion."""
            return "Fetched#0001"

    bot = _bot(
        get_user=Mock(return_value=None),
        fetch_user=AsyncMock(return_value=User()),
        guilds=[],
    )
    cog = DevCog(bot)
    interaction, _, followup = _interaction()

    await DevCog.inspect.callback(cog, interaction, "user", "321")

    bot.fetch_user.assert_awaited_once_with(321)
    assert "**ID:** 321" in followup.sent[0]["embed"].description


async def test_inspect_server_labels_discord_members_as_cached(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify server inspection reuses the cached membership caveat."""

    async def command_stats(**_filters: object) -> tuple[int, str | None]:
        """Return empty command analytics."""
        await asyncio.sleep(0)
        return 0, None

    monkeypatch.setattr("src.cogs.dev.command_stats", command_stats)
    server = SimpleNamespace(
        id=456,
        owner_id=789,
        name="Test server",
        member_count=40,
        members=[SimpleNamespace(bot=True)],
        channels=[],
        roles=[],
        created_at=datetime(2024, 1, 1, tzinfo=UTC),
        icon=None,
    )
    bot = _bot(get_guild=Mock(return_value=server))
    cog = DevCog(bot)
    interaction, _, followup = _interaction()

    await DevCog.inspect.callback(cog, interaction, "server", "456")

    card = followup.sent[0]["embed"]
    assert "**Members (cached; may be outdated):** 40" in card.fields[0].value
    assert "humans" not in card.fields[0].value
    assert "bots" not in card.fields[0].value
    assert "**Commands used (retained):** 0" in card.fields[1].value
    assert followup.sent[0]["ephemeral"] is True


@pytest.mark.parametrize(
    ("target", "value"),
    [
        ("user", "not-a-number"),
        ("server", "not-a-number"),
        ("user", "1" * 21),
        ("server", "1" * 21),
    ],
)
async def test_inspect_rejects_invalid_ids(target: str, value: str) -> None:
    """Verify unparseable and absurdly long IDs are rejected before any lookup."""
    bot = _bot(get_user=Mock(), get_guild=Mock())
    cog = DevCog(bot)
    interaction, response, _ = _interaction()

    await DevCog.inspect.callback(cog, interaction, target, value)

    bot.get_user.assert_not_called()
    bot.get_guild.assert_not_called()
    assert response.deferred == []
    sent = response.sent[0]
    assert sent["ephemeral"] is True
    assert sent["embed"].description == _text("dev-inspect-id-invalid")


async def test_inspect_user_defers_before_fetching(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify the response is deferred before the uncached user fetch starts."""
    order: list[str] = []

    class User:
        """Supply the Discord user fields shown by the diagnostic embed."""

        id = 321
        display_avatar = SimpleNamespace(url="https://example.com/avatar.png")

        def __str__(self) -> str:
            """Return a stable username for the output assertion."""
            return "Fetched#0001"

    async def command_stats(**_filters: object) -> tuple[int, None]:
        """Return empty command analytics."""
        await asyncio.sleep(0)
        return 0, None

    async def fetch_user(_user_id: int) -> User:
        """Record when the user fetch is awaited."""
        await asyncio.sleep(0)
        order.append("fetch")
        return User()

    monkeypatch.setattr("src.cogs.dev.command_stats", command_stats)
    bot = _bot(
        get_user=Mock(return_value=None),
        fetch_user=AsyncMock(side_effect=fetch_user),
        guilds=[],
    )
    cog = DevCog(bot)
    interaction, response, followup = _interaction()
    record_defer = response.defer

    async def defer(*, thinking: bool, ephemeral: bool) -> None:
        """Record when the response is deferred."""
        order.append("defer")
        await record_defer(thinking=thinking, ephemeral=ephemeral)

    interaction.response.defer = defer

    await DevCog.inspect.callback(cog, interaction, "user", "321")

    assert order == ["defer", "fetch"]
    assert response.deferred == [{"thinking": True, "ephemeral": True}]
    assert "**ID:** 321" in followup.sent[0]["embed"].description


async def test_inspect_reports_a_missing_user() -> None:
    """Verify a failed cached and REST user lookup is reported privately."""
    bot = _bot(
        get_user=Mock(return_value=None),
        fetch_user=AsyncMock(side_effect=discord.NotFound(Mock(), "Unknown User")),
    )
    cog = DevCog(bot)
    interaction, response, followup = _interaction()

    await DevCog.inspect.callback(cog, interaction, "user", "404")

    assert response.deferred == [{"thinking": True, "ephemeral": True}]
    sent = followup.sent[0]
    assert sent["ephemeral"] is True
    assert sent["embed"].description == _text("dev-inspect-user-missing")


async def test_inspect_reports_a_missing_server() -> None:
    """Verify an unjoined server is reported privately."""
    bot = _bot(get_guild=Mock(return_value=None))
    cog = DevCog(bot)
    interaction, response, followup = _interaction()

    await DevCog.inspect.callback(cog, interaction, "server", "404")

    assert response.deferred == [{"thinking": True, "ephemeral": True}]
    sent = followup.sent[0]
    assert sent["ephemeral"] is True
    assert sent["embed"].description == _text("dev-inspect-server-missing")


@pytest.mark.usefixtures("database")
async def test_ban_persists_the_state_event_and_reason() -> None:
    """Verify /dev ban stores the target, records one event, and confirms the count."""
    moderation = ModerationService()
    cog = DevCog(_bot(moderation=moderation))
    interaction, response, followup = _interaction(user_id=9)

    await DevCog.ban.callback(cog, interaction, "user", "123", "Abuse")

    target = await ModerationTarget.get(target_type="user", target_id=123)
    assert (target.active, target.reason, target.updated_by) == (True, "Abuse", 9)
    event = await ModerationEvent.get(target_type="user", target_id=123)
    assert (event.action, event.reason, event.actor_id) == ("ban", "Abuse", 9)
    assert moderation.is_banned(123, None) is True
    assert response.deferred == [{"thinking": True, "ephemeral": True}]
    sent = followup.sent[0]
    assert sent["ephemeral"] is True
    assert sent["embed"].description == _text(
        "dev-ban-success", type="user", id=123, count=1
    )
    assert [(field.name, field.value) for field in sent["embed"].fields] == [
        (_text("dev-maintenance-reason"), "Abuse")
    ]


@pytest.mark.usefixtures("database")
async def test_ban_reports_an_unformatted_snowflake_and_dms_the_reason() -> None:
    """A ban must show the raw ID and DM the user the reason and support link."""
    moderation = ModerationService()
    user = SimpleNamespace(locale=None, send=AsyncMock())
    bot = _bot(
        moderation=moderation,
        config=SimpleNamespace(support_url="https://support.example/help"),
        get_user=Mock(return_value=user),
    )
    cog = DevCog(bot)
    interaction, _, followup = _interaction(user_id=9)
    target_id = 749233584577052682
    await User.create(id=target_id, locale="de")

    await DevCog.ban.callback(cog, interaction, "user", str(target_id), "Abuse")

    sent = followup.sent[0]
    assert sent["embed"].description == _text(
        "dev-ban-success", type="user", id=str(target_id), count=1
    )
    assert "749,233" not in sent["embed"].description
    dm = user.send.await_args.kwargs
    assert dm["embed"].description == TEST_TRANSLATOR.text(
        discord.Locale.german, "moderation-banned"
    )
    assert [(field.name, field.value) for field in dm["embed"].fields] == [
        (
            TEST_TRANSLATOR.text(discord.Locale.german, "dev-maintenance-reason"),
            "Abuse",
        )
    ]
    button = dm["view"].children[0]
    assert button.url == "https://support.example/help"
    assert button.label == TEST_TRANSLATOR.text(discord.Locale.german, "link-support")


@pytest.mark.usefixtures("database")
async def test_ban_still_confirms_when_the_user_dm_is_blocked() -> None:
    """A closed DM must not fail the ban or its owner confirmation."""
    moderation = ModerationService()
    user = SimpleNamespace(
        locale=None, send=AsyncMock(side_effect=discord.Forbidden(Mock(), "blocked"))
    )
    cog = DevCog(_bot(moderation=moderation, get_user=Mock(return_value=user)))
    interaction, _, followup = _interaction()

    await DevCog.ban.callback(cog, interaction, "user", "123", "Abuse")

    assert moderation.is_banned(123, None) is True
    assert followup.sent[0]["embed"].description == _text(
        "dev-ban-success", type="user", id=str(123), count=1
    )
    assert [
        (field.name, field.value) for field in followup.sent[0]["embed"].fields
    ] == [
        (_text("dev-maintenance-reason"), "Abuse"),
        (_text("dev-dm-status"), _text("dev-dm-failed")),
    ]


@pytest.mark.usefixtures("database")
async def test_ban_server_reports_the_retained_count_without_a_reason_field() -> None:
    """Verify a server ban applies to the guild and omits an absent reason."""
    moderation = ModerationService()
    cog = DevCog(_bot(moderation=moderation))
    interaction, _, followup = _interaction()

    await DevCog.ban.callback(cog, interaction, "server", "456", None)

    assert moderation.is_banned(None, 456) is True
    sent = followup.sent[0]
    assert sent["embed"].description == _text(
        "dev-ban-success", type="server", id=456, count=1
    )
    assert sent["embed"].fields == []


@pytest.mark.usefixtures("database")
async def test_ban_twice_reports_already_banned_without_a_second_event() -> None:
    """Verify repeating a ban leaves one state row and one ban event."""
    moderation = ModerationService()
    cog = DevCog(_bot(moderation=moderation))
    first, _, _ = _interaction()
    second, _, followup = _interaction()

    await DevCog.ban.callback(cog, first, "user", "123", "Abuse")
    await DevCog.ban.callback(cog, second, "user", "123", "Abuse again")

    assert await ModerationEvent.filter(action="ban").count() == 1
    assert await ModerationTarget.filter().count() == 1
    assert followup.sent[0]["embed"].description == _text(
        "dev-ban-already", type="user", id=123, count=1
    )


@pytest.mark.usefixtures("database")
async def test_ban_rejects_an_owner_target() -> None:
    """Verify a bot owner cannot be banned and no state row is created."""
    cog = DevCog(_bot(owner_ids={123}))
    interaction, response, _ = _interaction()

    await DevCog.ban.callback(cog, interaction, "user", "123", "Abuse")

    assert await ModerationTarget.filter().count() == 0
    assert response.sent[0]["embed"].description == _text("dev-ban-owner")


@pytest.mark.usefixtures("database")
async def test_ban_rejects_an_invalid_id() -> None:
    """Verify an unparseable ID is rejected before the service is called."""
    moderation = SimpleNamespace(ban=AsyncMock())
    cog = DevCog(_bot(moderation=moderation))
    interaction, response, _ = _interaction()

    await DevCog.ban.callback(cog, interaction, "user", "1" * 21, None)

    moderation.ban.assert_not_awaited()
    assert response.sent[0]["embed"].description == _text("dev-inspect-id-invalid")


@pytest.mark.usefixtures("database")
async def test_ban_custom_stores_a_ban_pattern_without_dm() -> None:
    """Verify /dev ban type:custom saves the regex and never DMs matched users."""
    moderation = ModerationService()
    matched_user = SimpleNamespace(locale=None, send=AsyncMock())
    bot = _bot(moderation=moderation, get_user=Mock(return_value=matched_user))
    user = await User.create(id=77)
    await Account.create(
        puuid="matched-dm", user=user, username="sample#CBA70", region="eu"
    )
    cog = DevCog(bot)
    interaction, response, followup = _interaction(user_id=9)
    pattern = "^[a-z]+:sample#.*$"

    await DevCog.ban.callback(cog, interaction, "custom", pattern, "Loop")

    row = await ModerationPattern.get(pattern=pattern)
    assert (row.active, row.reason, row.updated_by) == (True, "Loop", 9)
    events = await ModerationEvent.filter(
        target_type="pattern", target_id=row.id
    ).order_by("id")
    assert [(event.action, event.reason, event.actor_id) for event in events] == [
        ("ban", "Loop", 9)
    ]
    assert moderation.is_pattern_banned(77) is True
    assert response.deferred == [{"thinking": True, "ephemeral": True}]
    sent = followup.sent[0]
    assert sent["ephemeral"] is True
    assert sent["embed"].description == _text("dev-ban-custom-success", pattern=pattern)
    assert [(field.name, field.value) for field in sent["embed"].fields] == [
        (_text("dev-maintenance-reason"), "Loop")
    ]
    bot.get_user.assert_not_called()
    bot.fetch_user.assert_not_awaited()
    matched_user.send.assert_not_awaited()


@pytest.mark.parametrize("pattern", ["(", "x" * 201])
@pytest.mark.usefixtures("database")
async def test_ban_custom_rejects_invalid_regexes(pattern: str) -> None:
    """Invalid or overlong regexes are rejected before deferring or saving."""
    moderation = ModerationService()
    cog = DevCog(_bot(moderation=moderation))
    interaction, response, _ = _interaction()

    await DevCog.ban.callback(cog, interaction, "custom", pattern, None)

    assert response.deferred == []
    assert response.sent[0]["embed"].description == _text("dev-ban-custom-invalid")
    assert await ModerationPattern.filter().count() == 0


@pytest.mark.usefixtures("database")
async def test_ban_custom_twice_reports_already_banned() -> None:
    """Repeating a custom pattern ban reports the existing ban."""
    moderation = ModerationService()
    cog = DevCog(_bot(moderation=moderation))
    first, _, _ = _interaction()
    second, _, followup = _interaction()
    pattern = "^[a-z]+:sample#.*$"

    await DevCog.ban.callback(cog, first, "custom", pattern, None)
    await DevCog.ban.callback(cog, second, "custom", pattern, None)

    assert await ModerationPattern.filter().count() == 1
    assert followup.sent[0]["embed"].description == _text(
        "dev-ban-custom-already", pattern=pattern
    )


@pytest.mark.usefixtures("database")
async def test_unban_custom_pattern_restores_matching_users() -> None:
    """Lifting a custom pattern ban clears matching linked users."""
    moderation = ModerationService()
    user = await User.create(id=101)
    await Account.create(
        puuid="synthetic", user=user, username="sample#CBA70", region="eu"
    )
    cog = DevCog(_bot(moderation=moderation))
    pattern = "^[a-z]+:sample#.*$"
    banning, _, _ = _interaction()
    await DevCog.ban.callback(cog, banning, "custom", pattern, "Loop")
    assert moderation.is_pattern_banned(101) is True
    unbanning, response, followup = _interaction()

    await DevCog.unban.callback(cog, unbanning, "custom", pattern, "Appeal accepted")

    row = await ModerationPattern.get(pattern=pattern)
    assert (row.active, row.reason) == (False, None)
    events = await ModerationEvent.filter(
        target_type="pattern", target_id=row.id
    ).order_by("id")
    assert [(event.action, event.reason, event.actor_id) for event in events] == [
        ("ban", "Loop", 1),
        ("unban", "Appeal accepted", 1),
    ]
    assert moderation.is_pattern_banned(101) is False
    assert response.deferred == [{"thinking": True, "ephemeral": True}]
    sent = followup.sent[0]
    assert sent["embed"].description == _text(
        "dev-unban-custom-success", pattern=pattern
    )
    assert [(field.name, field.value) for field in sent["embed"].fields] == [
        (_text("dev-maintenance-reason"), "Appeal accepted")
    ]


@pytest.mark.usefixtures("database")
async def test_unban_custom_reports_a_pattern_that_is_not_banned() -> None:
    """Lifting an unknown pattern reports that it is not active."""
    cog = DevCog(_bot(moderation=ModerationService()))
    interaction, _, followup = _interaction()

    await DevCog.unban.callback(cog, interaction, "custom", "^[a-z]+:sample#.*$", None)

    assert followup.sent[0]["embed"].description == _text(
        "dev-unban-custom-not-banned", pattern="^[a-z]+:sample#.*$"
    )


@pytest.mark.usefixtures("database")
async def test_unban_restores_access_and_keeps_the_history() -> None:
    """Verify /dev unban clears the state reason but retains both events."""
    moderation = ModerationService()
    cog = DevCog(_bot(moderation=moderation))
    banning, _, _ = _interaction()
    unbanning, _, followup = _interaction(user_id=10)

    await DevCog.ban.callback(cog, banning, "user", "123", "Abuse")
    await DevCog.unban.callback(cog, unbanning, "user", "123", "Appeal accepted")

    target = await ModerationTarget.get(target_type="user", target_id=123)
    assert (target.active, target.reason, target.updated_by) == (False, None, 10)
    assert moderation.is_banned(123, None) is False
    events = await ModerationEvent.filter(target_type="user", target_id=123)
    assert [(event.action, event.reason) for event in events] == [
        ("ban", "Abuse"),
        ("unban", "Appeal accepted"),
    ]
    sent = followup.sent[0]
    assert sent["embed"].description == _text(
        "dev-unban-success", type="user", id=123, count=1
    )
    assert [(field.name, field.value) for field in sent["embed"].fields] == [
        (_text("dev-maintenance-reason"), "Appeal accepted")
    ]


@pytest.mark.usefixtures("database")
async def test_unban_dms_the_user_the_lifted_ban_and_reason() -> None:
    """An unban must DM the user the lifted notice, reason, and support link."""
    moderation = ModerationService()
    user = SimpleNamespace(locale="de", send=AsyncMock())
    bot = _bot(
        moderation=moderation,
        config=SimpleNamespace(support_url="https://support.example/help"),
        get_user=Mock(return_value=user),
    )
    cog = DevCog(bot)
    banning, _, _ = _interaction(user_id=9)
    unbanning, _, followup = _interaction(user_id=10)
    target_id = 749233584577052682

    await DevCog.ban.callback(cog, banning, "user", str(target_id), "Abuse")
    user.send.reset_mock()
    await DevCog.unban.callback(
        cog, unbanning, "user", str(target_id), "Appeal accepted"
    )

    assert followup.sent[0]["embed"].description == _text(
        "dev-unban-success", type="user", id=str(target_id), count=1
    )
    dm = user.send.await_args.kwargs
    assert dm["embed"].description == TEST_TRANSLATOR.text(
        discord.Locale.german, "moderation-unbanned"
    )
    assert [(field.name, field.value) for field in dm["embed"].fields] == [
        (
            TEST_TRANSLATOR.text(discord.Locale.german, "dev-maintenance-reason"),
            "Appeal accepted",
        )
    ]
    button = dm["view"].children[0]
    assert button.url == "https://support.example/help"
    assert button.label == TEST_TRANSLATOR.text(discord.Locale.german, "link-support")


@pytest.mark.usefixtures("database")
async def test_unban_reports_when_the_user_dm_is_blocked() -> None:
    """A blocked unban DM must still confirm the unban and warn the owner."""
    moderation = ModerationService()
    user = SimpleNamespace(locale=None, send=AsyncMock())
    cog = DevCog(_bot(moderation=moderation, get_user=Mock(return_value=user)))
    banning, _, _ = _interaction()
    await DevCog.ban.callback(cog, banning, "user", "123", "Abuse")
    user.send.side_effect = discord.Forbidden(Mock(), "blocked")
    unbanning, _, followup = _interaction()

    await DevCog.unban.callback(cog, unbanning, "user", "123", "Appeal accepted")

    assert followup.sent[0]["embed"].description == _text(
        "dev-unban-success", type="user", id=str(123), count=1
    )
    assert [
        (field.name, field.value) for field in followup.sent[0]["embed"].fields
    ] == [
        (_text("dev-maintenance-reason"), "Appeal accepted"),
        (_text("dev-dm-status"), _text("dev-dm-failed")),
    ]


@pytest.mark.usefixtures("database")
async def test_unban_reports_a_target_that_is_not_banned() -> None:
    """Verify unbanning an unbanned target creates nothing and says so."""
    cog = DevCog(_bot(moderation=ModerationService()))
    interaction, _, followup = _interaction()

    await DevCog.unban.callback(cog, interaction, "server", "456", None)

    assert await ModerationEvent.filter().count() == 0
    assert await ModerationTarget.filter().count() == 0
    assert followup.sent[0]["embed"].description == _text(
        "dev-unban-not-banned", type="server", id=456
    )


@pytest.mark.usefixtures("database")
async def test_second_ban_cycle_reports_the_total_ban_count() -> None:
    """Verify the confirmation reports every retained ban for the target."""
    moderation = ModerationService()
    cog = DevCog(_bot(moderation=moderation))
    for callback in (DevCog.ban, DevCog.unban):
        interaction, _, _ = _interaction()
        await callback.callback(cog, interaction, "user", "123", None)
    third, _, followup = _interaction()

    await DevCog.ban.callback(cog, third, "user", "123", None)

    assert followup.sent[0]["embed"].description == _text(
        "dev-ban-success", type="user", id=123, count=2
    )
    assert moderation.is_banned(123, None) is True


@pytest.mark.usefixtures("database")
async def test_inspect_cards_show_the_ban_state_and_latest_ban(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify user and server inspection cards include retained moderation detail."""

    async def command_stats(**_filters: object) -> tuple[int, None]:
        """Return empty command analytics."""
        await asyncio.sleep(0)
        return 0, None

    monkeypatch.setattr("src.cogs.dev.command_stats", command_stats)
    moderation = ModerationService()
    await moderation.ban("user", 123, "Chargeback", 9)
    await moderation.ban("server", 456, "Raid", 9)

    class User:
        """Supply the Discord user fields shown by the diagnostic embed."""

        id = 123
        display_avatar = SimpleNamespace(url="https://example.com/avatar.png")

        def __str__(self) -> str:
            """Return a stable username for the output assertion."""
            return "Player#0001"

    server = SimpleNamespace(
        id=456,
        owner_id=789,
        name="Test server",
        member_count=40,
        channels=[],
        roles=[],
        created_at=datetime(2024, 1, 1, tzinfo=UTC),
        icon=None,
    )
    cog = DevCog(
        _bot(
            moderation=moderation,
            get_user=Mock(return_value=User()),
            get_guild=Mock(return_value=server),
            guilds=[],
        )
    )
    user_interaction, _, user_followup = _interaction()
    server_interaction, _, server_followup = _interaction()

    await DevCog.inspect.callback(cog, user_interaction, "user", "123")
    await DevCog.inspect.callback(cog, server_interaction, "server", "456")

    user_card = user_followup.sent[0]["embed"].description
    assert "**Banned:** Yes" in user_card
    assert "**Bans recorded:** 1" in user_card
    assert "**Latest ban reason:** Chargeback" in user_card
    server_card = server_followup.sent[0]["embed"].fields[1].value
    assert "**Banned:** Yes" in server_card
    assert "**Bans recorded:** 1" in server_card
    assert "**Latest ban reason:** Raid" in server_card


@pytest.mark.usefixtures("database")
async def test_inspect_user_without_a_ban_history_reports_zero() -> None:
    """Verify a target with no history shows state and count without a latest ban."""

    class User:
        """Supply the Discord user fields shown by the diagnostic embed."""

        id = 321
        display_avatar = SimpleNamespace(url="https://example.com/avatar.png")

        def __str__(self) -> str:
            """Return a stable username for the output assertion."""
            return "Fresh#0001"

    bot = _bot(get_user=Mock(return_value=User()), guilds=[])
    cog = DevCog(bot)
    interaction, _, followup = _interaction()

    await DevCog.inspect.callback(cog, interaction, "user", "321")

    card = followup.sent[0]["embed"].description
    assert "**Banned:** No" in card
    assert "**Bans recorded:** 0" in card
    assert "**Latest ban:**" not in card


async def test_announcement_read_marks_the_row_and_removes_the_button() -> None:
    """Verify the read handler records the marker and edits the message."""
    notices = SimpleNamespace(mark_read=AsyncMock())
    bot = _bot(dev_notices=notices)
    cog = DevCog(bot)
    assert bot.component_handlers["dev_announce_read"] == cog.announcement_read
    interaction, response, _ = _interaction(user_id=9)

    await cog.announcement_read(interaction, "7")

    notices.mark_read.assert_awaited_once_with(9, 7)
    edited = response.edited[0]
    assert edited["view"] is None
    assert edited["embed"].description == _text("dev-announcement-read")


async def test_announcement_read_failure_keeps_the_button() -> None:
    """Verify a failed read write is reported privately without editing."""
    notices = SimpleNamespace(
        mark_read=AsyncMock(side_effect=DBConnectionError("synthetic failure"))
    )
    bot = _bot(dev_notices=notices)
    cog = DevCog(bot)
    interaction, response, _ = _interaction()

    await cog.announcement_read(interaction, "7")

    assert response.edited == []
    sent = response.sent[0]
    assert sent["ephemeral"] is True
    assert sent["embed"].description == _text("dev-write-failed")


@pytest.mark.usefixtures("database")
async def test_mark_read_tolerates_a_duplicate_insert_race(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify a losing concurrent mark-read write is treated as already read."""
    service = DevNotices(_bot())
    announcement = await service.publish("notice", created_by=1)
    await service.mark_read(5, announcement.id)

    async def race(**_kwargs: object) -> None:
        await asyncio.sleep(0)
        raise IntegrityError("duplicate key value violates unique constraint")

    monkeypatch.setattr(DevAnnouncementRead, "get_or_create", race)

    await service.mark_read(5, announcement.id)

    assert await DevAnnouncementRead.filter(user_id=5).count() == 1


def test_staff_cog_module_is_removed() -> None:
    """Verify the replaced staff module no longer exists."""
    with pytest.raises(ModuleNotFoundError):
        importlib.import_module("src.cogs.staff")
