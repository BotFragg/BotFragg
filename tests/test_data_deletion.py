"""Behavior and regression checks for data deletion."""

from __future__ import annotations

import asyncio
import base64
import json
import time
from types import SimpleNamespace, SimpleNamespace as NS
from unittest.mock import AsyncMock, Mock
from uuid import UUID

import discord
import pytest
from asyncpg.exceptions import DeadlockDetectedError
from cryptography.fernet import Fernet
from tortoise.queryset import DeleteQuery

from src.bot import BotFraggCommandTree
from src.cogs.events import EventsCog
from src.cogs.valorant.alerts import AlertsCog
from src.cogs.valorant.battlepass import BattlepassCog
from src.cogs.valorant.logout import LogoutCog
from src.cogs.valorant.penalties import PenaltiesCog
from src.localization import BotFraggTranslator
from src.models import (
    Account,
    Alert,
    CommandInvocation,
    DevAnnouncement,
    DevAnnouncementRead,
    DevMaintenance,
    ModerationEvent,
    ModerationTarget,
    User,
)
from src.services.accounts import delete_user_data
from src.services.analytics import command_analytics
from src.services.auth import AuthService
from src.services.catalog import Skin
from src.services.crypto import AuthVault
from src.services.moderation import ModerationService
from tests.helpers import (
    RecordingFollowup,
    RecordingResponse,
    _localized_bot,
    _localized_interaction,
    _text,
    _user,
)


def lifetime_jwt(**claims):
    payload = base64.urlsafe_b64encode(json.dumps(claims).encode()).decode().rstrip("=")
    return f"x.{payload}.x"


def auth_service(http=None):
    return AuthService(
        NS(
            token_refresh_buffer_minutes=5,
            auto_refresh_tokens=True,
            max_accounts_per_user=10,
        ),
        http or NS(),
        AuthVault(Fernet.generate_key().decode()),
    )


@pytest.mark.usefixtures("backend_database")
@pytest.mark.parametrize(
    "mode", ["missions", "mission_bars", "penalties", "penalties_page", "testalerts"]
)
@pytest.mark.parametrize("change", ["delete", "relink"])
async def test_pending_account_responses_reject_deleted_or_recreated_accounts(
    mode, change
):
    owner = await User.create(id=101, current_account_id="synthetic")
    account = await Account.create(
        puuid="synthetic", user=owner, username="PrivateName#TEST"
    )
    skin = Skin(str(UUID(int=1)), "offer", "Synthetic", None, None)
    await Alert.create(account=account, skin_uuid=skin.uuid)

    async def mutate():
        await delete_user_data(owner.id)
        if change == "relink":
            replacement = await User.create(id=owner.id)
            await Account.create(
                puuid=account.puuid, user=replacement, username="Replacement#TEST"
            )

    async def gameplay(_account, **_):
        if mode != "mission_bars":
            await mutate()
        if mode in {"missions", "mission_bars"}:
            return [
                {
                    "type": "Daily Missions",
                    "title": "PRIVATE MISSION",
                    "xp": 100,
                    "complete": False,
                    "expires": None,
                    "tasks": [],
                }
            ]
        return [
            {
                "infraction": "PRIVATE PENALTY",
                "expires": None,
                "games_remaining": 3,
                "platform_scope": "All platforms",
                "effects": [],
            }
        ]

    async def bars():
        if mode == "mission_bars":
            await mutate()
        return "#", "."

    async def storefront(_account, **_kwargs):
        await mutate()
        return NS(expires=4_000_000_000)

    bot = _localized_bot(
        register_component=lambda *_: None,
        gameplay=NS(missions=gameplay, penalties=gameplay),
        emoji_service=NS(battlepass_bars=bars, skin_name=lambda name, _: name),
        auth=NS(ensure=AsyncMock(return_value=NS(success=True))),
        shop=NS(storefront=storefront),
        catalog=NS(get_skin=lambda _: skin),
    )
    interaction = _localized_interaction(
        user=_user(owner.id, send=AsyncMock()),
    )
    if mode in {"missions", "mission_bars"}:
        await BattlepassCog.missions.callback(BattlepassCog(bot), interaction)
    elif mode == "penalties":
        await PenaltiesCog.penalties.callback(PenaltiesCog(bot), interaction)
    elif mode == "penalties_page":
        await PenaltiesCog(bot).penalties_page(interaction, "synthetic,0")
    else:
        await AlertsCog.testalerts.callback(AlertsCog(bot), interaction)
    interaction.user.send.assert_not_awaited()
    interaction.edit_original_response.assert_not_awaited()
    interaction.followup.send.assert_awaited_once()
    result = interaction.followup.send.await_args.kwargs
    assert result["ephemeral"]
    assert result["embed"].description == bot.translator.text(
        interaction.locale, "error-account-unavailable"
    )


@pytest.mark.usefixtures("backend_database")
@pytest.mark.parametrize("change", ["remove", "replace", "rename"])
async def test_manual_alert_rechecks_original_alert_and_current_account_name(change):
    owner = await User.create(id=101, current_account_id="synthetic")
    account = await Account.create(
        puuid="synthetic", user=owner, username="FormerName#TEST"
    )
    skin = Skin(str(UUID(int=1)), "offer", "Synthetic", None, None)
    alert = await Alert.create(account=account, skin_uuid=skin.uuid)

    async def storefront(_account, **_kwargs):
        if change == "rename":
            await Account.filter(puuid=account.puuid).update(
                username="CurrentName#TEST"
            )
        else:
            await alert.delete()
            if change == "replace":
                await Alert.create(id=alert.id, account=account, skin_uuid=skin.uuid)
        return NS(expires=4_000_000_000)

    bot = _localized_bot(
        register_component=lambda *_: None,
        auth=NS(ensure=AsyncMock(return_value=NS(success=True))),
        shop=NS(storefront=storefront),
        catalog=NS(get_skin=lambda _: skin),
        emoji_service=NS(skin_name=lambda name, _: name),
    )
    interaction = _localized_interaction(
        user=_user(owner.id, send=AsyncMock()),
    )
    await AlertsCog.testalerts.callback(AlertsCog(bot), interaction)
    if change == "rename":
        interaction.user.send.assert_awaited_once()
        card = interaction.user.send.await_args.kwargs["embed"]
        assert "CurrentName#TEST" in card.description
        assert "FormerName#TEST" not in card.description
    else:
        interaction.user.send.assert_not_awaited()
        assert interaction.followup.send.await_args.kwargs["ephemeral"]


# SuggestionFollower was the only cross-user table. With it removed, a real
# Postgres deadlock cannot be produced through delete_user_data alone, so the
# bounded retry path is covered by injecting the exception.
@pytest.mark.usefixtures("backend_database")
@pytest.mark.parametrize("failure", [DeadlockDetectedError, ValueError])
async def test_failed_deletion_retries_only_deadlocks_and_preserves_all_data(
    monkeypatch, failure
):
    owner = await User.create(id=101)
    await CommandInvocation.create(command="shop", user_id=owner.id)
    original = DeleteQuery._execute
    attempts = 0

    async def failed_delete(query):
        nonlocal attempts
        if query.model is User:
            attempts += 1
            raise failure("Synthetic deletion failure")
        return await original(query)

    monkeypatch.setattr(DeleteQuery, "_execute", failed_delete)
    async with command_analytics(owner.id) as cancelled:
        with pytest.raises(failure):
            await delete_user_data(owner.id)
        assert not cancelled.is_set()
        for model in (User, CommandInvocation):
            assert await model.exists()
        assert attempts == (3 if failure is DeadlockDetectedError else 1)
        monkeypatch.setattr(DeleteQuery, "_execute", original)
        assert await delete_user_data(owner.id)
        assert cancelled.is_set()


@pytest.mark.usefixtures("database")
async def test_delete_data_without_riot_profile():
    user = await User.create(id=101)
    await CommandInvocation.create(command="shop", user_id=user.id)
    assert await delete_user_data(101)
    assert not await User.exists(id=101)
    assert await CommandInvocation.exists(user_id=101)
    assert not await delete_user_data(101)


@pytest.mark.usefixtures("database")
async def test_delete_data_removes_announcement_read_but_keeps_announcement():
    user = await User.create(id=103)
    announcement = await DevAnnouncement.create(message="Synthetic", created_by=104)
    maintenance = await DevMaintenance.create(
        id=1, enabled=True, reason="Synthetic", updated_by=104
    )
    read = await DevAnnouncementRead.create(
        user_id=user.id, announcement_id=announcement.id
    )

    assert await delete_user_data(user.id)

    assert not await DevAnnouncementRead.filter(id=read.id).exists()
    assert await DevAnnouncement.filter(id=announcement.id).exists()
    assert await DevMaintenance.filter(id=maintenance.id).exists()


@pytest.mark.usefixtures("database")
async def test_delete_data_returns_true_for_read_only_announcement_row():
    announcement = await DevAnnouncement.create(message="Synthetic", created_by=104)
    read = await DevAnnouncementRead.create(
        user_id=105, announcement_id=announcement.id
    )

    assert await delete_user_data(105)

    assert not await DevAnnouncementRead.filter(id=read.id).exists()
    assert await DevAnnouncement.filter(id=announcement.id).exists()


@pytest.mark.usefixtures("database")
async def test_deletedata_completion_does_not_recreate_personal_data():
    await User.create(id=102)
    await delete_user_data(102)
    interaction = SimpleNamespace(
        user=SimpleNamespace(id=102), guild_id=None, channel_id=None
    )
    await EventsCog(SimpleNamespace()).on_app_command_completion(
        interaction, SimpleNamespace(qualified_name="deletedata")
    )
    assert not await CommandInvocation.exists(user_id=102)


@pytest.mark.usefixtures("database")
@pytest.mark.parametrize(
    "case", ["success", "failure", "missing", "deletedata", "autocomplete"]
)
async def test_command_tree_records_only_successful_commands(monkeypatch, case):
    invoke = AsyncMock()
    monkeypatch.setattr(discord.app_commands.CommandTree, "_call", invoke)
    interaction = NS(
        type=discord.InteractionType.autocomplete
        if case == "autocomplete"
        else discord.InteractionType.application_command,
        data={"name": "localized-name"},
        user=NS(id=104),
        locale=discord.Locale.american_english,
        command=None
        if case == "missing"
        else NS(
            qualified_name="deletedata" if case == "deletedata" else "settings privacy"
        ),
        command_failed=case == "failure",
        guild_id=105,
        channel_id=106,
    )
    tree = object.__new__(BotFraggCommandTree)
    tree.client = NS(dev_notices=NS(deliver=AsyncMock()))
    await tree._call(interaction)
    invoke.assert_awaited_once()
    rows = await CommandInvocation.filter(user_id=104)
    assert len(rows) == (1 if case == "success" else 0)
    if rows:
        assert (rows[0].command, rows[0].guild_id, rows[0].channel_id) == (
            "settings privacy",
            105,
            106,
        )


@pytest.mark.usefixtures("database")
async def test_command_tree_suppresses_completion_after_concurrent_deletion(
    monkeypatch,
):
    started, resume = asyncio.Event(), asyncio.Event()

    async def invoke(tree, interaction):
        started.set()
        await resume.wait()

    monkeypatch.setattr(discord.app_commands.CommandTree, "_call", invoke)
    tree = object.__new__(BotFraggCommandTree)
    tree.client = NS(dev_notices=NS(deliver=AsyncMock()))
    interaction = NS(
        type=discord.InteractionType.application_command,
        data={"name": "shop"},
        user=NS(id=105),
        locale=discord.Locale.american_english,
        guild_id=None,
        channel_id=None,
        command=NS(qualified_name="shop"),
        command_failed=False,
    )
    pending = asyncio.create_task(tree._call(interaction))
    await started.wait()
    await delete_user_data(105)
    resume.set()
    await pending
    assert not await CommandInvocation.exists(user_id=105)
    await tree._call(interaction)
    assert await CommandInvocation.filter(user_id=105).count() == 1


@pytest.mark.asyncio
async def test_deletedata_invalidates_pending_login(database):
    auth = auth_service()
    await User.create(id=101)
    auth.login_url(101)
    nonce = auth._pending_nonces[101][0]
    auth.http = NS(
        request=AsyncMock(
            return_value=NS(
                status=200,
                data={
                    "access_token": lifetime_jwt(
                        sub="synthetic", exp=int(time.time()) + 3600
                    ),
                    "id_token": lifetime_jwt(nonce=nonce),
                    "refresh_token": "synthetic-refresh",
                },
            )
        )
    )
    auth._user_info = AsyncMock(return_value={"game_name": "Example", "tag_line": "NA"})
    auth._entitlement = AsyncMock(return_value="synthetic-ent")
    auth._region = AsyncMock(return_value="na")
    bot = NS(
        auth=auth,
        translator=BotFraggTranslator(),
        shop=NS(clear_cached_storefront=AsyncMock()),
        config=NS(analytics_retention_days=90),
    )
    interaction = _localized_interaction(user=_user(101), client=bot)
    await LogoutCog.deletedata.callback(LogoutCog(bot), interaction, True)
    result = await auth.redeem_callback(101, "http://localhost/redirect?code=synthetic")
    assert not result.success and not await User.exists(id=101), (
        "An outstanding login recreated deleted user data"
    )


@pytest.mark.asyncio
async def test_inflight_login_cannot_recreate_deleted_data(database):
    auth = auth_service()
    await User.create(id=101)
    auth.login_url(101)
    nonce = auth._pending_nonces[101][0]
    entered, resume = asyncio.Event(), asyncio.Event()

    async def exchange(*args, **kwargs):
        entered.set()
        await resume.wait()
        return NS(
            status=200,
            data={
                "access_token": lifetime_jwt(
                    sub="synthetic", exp=int(time.time()) + 3600
                ),
                "id_token": lifetime_jwt(nonce=nonce),
                "refresh_token": "synthetic-refresh",
            },
        )

    auth.http = NS(request=exchange)
    auth._user_info = AsyncMock(return_value={"game_name": "Example", "tag_line": "NA"})
    auth._entitlement = AsyncMock(return_value="synthetic-ent")
    auth._region = AsyncMock(return_value="na")
    login = asyncio.create_task(
        auth.redeem_callback(101, "http://localhost/redirect?code=synthetic")
    )
    await entered.wait()
    bot = NS(
        auth=auth,
        translator=BotFraggTranslator(),
        shop=NS(clear_cached_storefront=AsyncMock()),
        config=NS(analytics_retention_days=90),
    )
    interaction = _localized_interaction(user=_user(101), client=bot)
    await LogoutCog.deletedata.callback(LogoutCog(bot), interaction, True)
    resume.set()
    result = await login
    assert not result.success and not await User.exists(id=101), (
        "Login started before deletion recreated data after deletion completed"
    )
    assert result.error_key == "login-attempt-expired"
    auth.login_url(101)
    nonce = auth._pending_nonces[101][0]
    fresh = await auth.redeem_callback(101, "http://localhost/redirect?code=fresh")
    assert fresh.success and await User.exists(id=101)
    assert not auth._login_cancellations
    assert not auth._login_locks


@pytest.mark.usefixtures("database")
async def test_delete_user_data_keeps_operational_command_logs() -> None:
    """Account data is deleted; command logs remain for the configured window."""
    user = await User.create(id=901)
    account = await Account.create(puuid="delete-me", user=user, username="Delete#NA")
    await Alert.create(
        account=account, skin_uuid=UUID("11111111-1111-1111-1111-111111111111")
    )
    await CommandInvocation.create(command="shop", user_id=user.id)

    assert await delete_user_data(user.id)
    assert not await User.exists(id=user.id)
    assert not await Account.exists(puuid=account.puuid)
    assert not await Alert.exists(account_id=account.puuid)
    assert await CommandInvocation.exists(user_id=user.id)


@pytest.mark.usefixtures("database")
async def test_delete_user_data_keeps_moderation_state_and_history() -> None:
    """Deleting account data leaves bans and their audit events untouched."""
    moderation = ModerationService()
    await User.create(id=902)
    await moderation.ban("user", 902, "Abuse", 9)

    assert await delete_user_data(902)

    assert not await User.exists(id=902)
    target = await ModerationTarget.get(target_type="user", target_id=902)
    assert (target.active, target.reason) == (True, "Abuse")
    events = await ModerationEvent.filter(target_type="user", target_id=902)
    assert [(event.action, event.reason) for event in events] == [("ban", "Abuse")]


async def test_deletedata_no_data_reports_the_retention_window(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The no-data reply still states the command-log and moderation retention."""
    monkeypatch.setattr(
        "src.cogs.valorant.logout.list_accounts", AsyncMock(return_value=[])
    )
    monkeypatch.setattr(
        "src.cogs.valorant.logout.delete_user_data", AsyncMock(return_value=False)
    )
    bot = _localized_bot(
        config=SimpleNamespace(analytics_retention_days=30),
        auth=AuthService(SimpleNamespace(), SimpleNamespace(), SimpleNamespace()),
    )
    interaction = _localized_interaction(
        user=_user(123), response=RecordingResponse(), followup=RecordingFollowup()
    )

    await LogoutCog.deletedata.callback(LogoutCog(bot), interaction, True)

    assert interaction.followup.sent[0]["embed"].description == _text(
        "deletedata-no-data", days=30
    )


async def test_deletedata_clears_cached_shops_after_database_delete(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify that deletedata clears cached shops after database delete."""
    events: list[object] = []
    accounts = [SimpleNamespace(puuid="first"), SimpleNamespace(puuid="second")]

    async def list_accounts(user_id: int) -> list[SimpleNamespace]:
        """Return the configured accounts for the requested Discord user."""
        await asyncio.sleep(0)
        events.append(("list", user_id))
        return accounts

    async def delete_user_data(user_id: int) -> bool:
        """Record deletion of the user's stored data."""
        await asyncio.sleep(0)
        events.append(("delete", user_id))
        return True

    class Shop:
        """Return deterministic storefront data and record account lookups for alert and command assertions."""

        async def clear_cached_storefront(self, account_id: str) -> None:
            """Record removal of the account's cached storefront."""
            events.append(("clear", account_id))

    monkeypatch.setattr("src.cogs.valorant.logout.list_accounts", list_accounts)
    monkeypatch.setattr("src.cogs.valorant.logout.delete_user_data", delete_user_data)
    interaction = _localized_interaction(
        user=_user(123), response=RecordingResponse(), followup=RecordingFollowup()
    )

    await LogoutCog.deletedata.callback(
        LogoutCog(
            _localized_bot(
                shop=Shop(),
                auth=AuthService(
                    SimpleNamespace(), SimpleNamespace(), SimpleNamespace()
                ),
                config=SimpleNamespace(analytics_retention_days=90),
            )
        ),
        interaction,
        True,
    )

    assert interaction.response.deferred == [{"thinking": True, "ephemeral": True}]
    assert [message["ephemeral"] for message in interaction.followup.sent] == [True]
    assert events == [
        ("list", 123),
        ("delete", 123),
        ("clear", "first"),
        ("clear", "second"),
    ]


async def test_deletedata_confirmation_uses_configured_retention(monkeypatch):
    """The confirmation reports the operator's analytics retention window."""
    monkeypatch.setattr(
        "src.cogs.valorant.logout.list_accounts", AsyncMock(return_value=[])
    )
    monkeypatch.setattr(
        "src.cogs.valorant.logout.delete_user_data", AsyncMock(return_value=True)
    )
    bot = _localized_bot(
        config=SimpleNamespace(analytics_retention_days=30),
        shop=SimpleNamespace(clear_cached_storefront=AsyncMock()),
        auth=AuthService(SimpleNamespace(), SimpleNamespace(), SimpleNamespace()),
    )
    interaction = _localized_interaction(
        user=_user(123), response=RecordingResponse(), followup=RecordingFollowup()
    )

    await LogoutCog.deletedata.callback(LogoutCog(bot), interaction, True)

    assert interaction.followup.sent[0]["embed"].description == _text(
        "deletedata-success", days=30
    )


@pytest.mark.asyncio
async def test_logout_cancels_inflight_login_and_clears_cached_shop(database):
    """A login that started before /logout must not re-store the credentials."""
    auth = auth_service()
    owner = await User.create(id=101, current_account_id="synthetic")
    await Account.create(
        puuid="synthetic",
        user=owner,
        username="Example#NA",
        auth_blob=auth.vault.encrypt(
            {"rso": lifetime_jwt(sub="synthetic", exp=int(time.time()) + 3600)}
        ),
    )
    auth.login_url(101)
    nonce = auth._pending_nonces[101][0]
    entered, resume = asyncio.Event(), asyncio.Event()

    async def exchange(*_args, **_kwargs):
        entered.set()
        await resume.wait()
        return NS(
            status=200,
            data={
                "access_token": lifetime_jwt(
                    sub="synthetic", exp=int(time.time()) + 3600
                ),
                "id_token": lifetime_jwt(nonce=nonce),
                "refresh_token": "synthetic-refresh",
            },
        )

    auth.http = NS(request=exchange)
    auth._user_info = AsyncMock(return_value={"game_name": "Example", "tag_line": "NA"})
    auth._entitlement = AsyncMock(return_value="synthetic-ent")
    auth._region = AsyncMock(return_value="na")
    login = asyncio.create_task(
        auth.redeem_callback(101, "http://localhost/redirect?code=synthetic")
    )
    await entered.wait()
    shop = NS(clear_cached_storefront=AsyncMock())
    crosshair = NS(invalidate=Mock())
    bot = NS(auth=auth, translator=BotFraggTranslator(), shop=shop, crosshair=crosshair)
    interaction = _localized_interaction(user=_user(101), client=bot)

    await LogoutCog.logout.callback(LogoutCog(bot), interaction, None)
    resume.set()
    result = await login

    assert not result.success and result.error_key == "login-attempt-expired"
    assert (await Account.get(puuid="synthetic")).auth_blob is None, (
        "A login started before /logout re-stored the credentials"
    )
    shop.clear_cached_storefront.assert_awaited_once_with("synthetic")
