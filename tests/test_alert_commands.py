"""Behavior and regression checks for alert commands."""

from __future__ import annotations

import logging
import time
from types import SimpleNamespace as NS
from unittest.mock import AsyncMock
from uuid import UUID

import pytest
from cryptography.fernet import Fernet

from src.cogs.valorant.alerts import AlertsCog
from src.models import Account, Alert, User
from src.services.auth import AuthService
from src.services.catalog import CatalogService, Skin
from src.services.crypto import AuthVault
from src.services.http import HTTPResult
from src.services.quotas import QuotaExceededError
from src.services.shop import ShopService
from tests.helpers import _fake_jwt, _localized_bot, _localized_interaction


def test_alert_keeps_qotix_direct_skin_input() -> None:
    """Verify that alert keeps Qotix direct skin input."""
    command = AlertsCog.alert
    assert [(p.name, p.required) for p in command.parameters] == [
        ("skin", True),
        ("account", False),
    ]
    assert all(p.autocomplete for p in command.parameters)


async def test_alert_account_choice_overrides_the_default_without_switching(
    backend_database,
):
    owner = await User.create(id=101, current_account_id="main")
    other = await User.create(id=102)
    await Account.create(puuid="main", user=owner, username="Main#NA")
    await Account.create(puuid="alt", user=owner, username="Alt#EU")
    await Account.create(puuid="foreign", user=other, username="Other#EU")
    bot = _localized_bot(
        register_component=lambda *_: None,
        catalog=NS(get_skin=lambda uuid: Skin(uuid, "offer", "Skin", None, None)),
        emoji_service=NS(skin_name=lambda name, _tier: name),
    )
    cog = AlertsCog(bot)
    interaction = _localized_interaction(user=NS(id=owner.id))
    choices = await cog.account_autocomplete(interaction, "")
    assert {choice.value for choice in choices} == {"all", "main", "alt"}

    async def add(index, account=None):
        skin = UUID(int=index)
        await AlertsCog.alert.callback(cog, interaction, str(skin), account)
        return set(
            await Alert.filter(skin_uuid=skin).values_list("account_id", flat=True)
        )

    assert await add(1) == {"main"}
    assert await add(2, "Alt#EU") == {"alt"}
    assert await add(2, "all") == {"main", "alt"}
    assert "Main#NA" in interaction.followup.send.await_args.kwargs["embed"].description
    assert await add(2, "all") == {"main", "alt"}
    assert "already" in interaction.followup.send.await_args.kwargs["embed"].description
    assert not (await User.get(id=owner.id)).alert_all_accounts

    await User.filter(id=owner.id).update(alert_all_accounts=True)
    assert await add(3) == {"main", "alt"}
    result = interaction.followup.send.await_args.kwargs
    assert result["ephemeral"]
    assert [b.owner_id for b in result["view"].children] == [101, 101]
    assert all(n in result["embed"].description for n in ("Main#NA", "Alt#EU"))
    assert await add(4, "alt") == {"alt"}
    assert await add(5, "foreign") == set()
    assert await add(6, " ") == set()
    assert (await User.get(id=owner.id)).current_account_id == "main"
    assert await Alert.filter(skin_uuid=UUID(int=1)).count() == 1


@pytest.mark.usefixtures("database")
async def test_all_accounts_caps_menu_and_keeps_every_removal_button():
    owner = await User.create(id=101)
    for i in range(26):
        await Account.create(puuid=str(i), user=owner, username=f"Account{i}#NA")
    bot = _localized_bot(
        register_component=lambda *_: None,
        catalog=NS(get_skin=lambda uuid: Skin(uuid, "offer", "Skin", None, None)),
        emoji_service=NS(skin_name=lambda name, _tier: name),
    )
    cog = AlertsCog(bot)
    interaction = _localized_interaction(user=NS(id=owner.id))
    choices = await cog.account_autocomplete(interaction, "")
    assert len(choices) == 25 and choices[0].value == "all"
    await AlertsCog.alert.callback(cog, interaction, str(UUID(int=1)), "all")
    confirmations = [call.kwargs for call in interaction.followup.send.await_args_list]
    assert [len(m["view"].children) for m in confirmations] == [25, 1]
    assert all(m["ephemeral"] for m in confirmations)
    buttons = [b for m in confirmations for b in m["view"].children]
    assert len({b.payload for b in buttons}) == 26


@pytest.mark.usefixtures("backend_database")
async def test_testalerts_charges_the_storefront_quota() -> None:
    """A test alert must not bypass the storefront cache-miss quota."""
    owner = await User.create(id=101)
    account = await Account.create(
        puuid="alert-account", user=owner, username="Alert#TEST"
    )
    await Alert.create(account=account, skin_uuid=UUID(int=1))
    shop = NS(storefront=AsyncMock(side_effect=QuotaExceededError(42)))
    bot = _localized_bot(
        register_component=lambda *_: None,
        auth=NS(ensure=AsyncMock(return_value=NS(success=True))),
        shop=shop,
        catalog=NS(),
        emoji_service=NS(),
    )
    interaction = _localized_interaction(
        user=NS(id=owner.id, send=AsyncMock()),
        response=NS(defer=AsyncMock(), is_done=lambda: True),
        followup=NS(send=AsyncMock()),
    )

    await AlertsCog.testalerts.callback(AlertsCog(bot), interaction)

    args, kwargs = shop.storefront.await_args
    assert args[0].puuid == "alert-account"
    assert kwargs["quota_user_id"] == owner.id
    interaction.user.send.assert_not_awaited()
    sent = interaction.followup.send.await_args.kwargs
    assert sent["ephemeral"] is True
    assert "too quickly" in sent["embed"].description


@pytest.mark.usefixtures("backend_database")
@pytest.mark.parametrize("alert_login_valid", [False, True])
async def test_testalerts_uses_alert_account_login(backend_database, alert_login_valid):
    owner = await User.create(id=101, current_account_id="selected")
    auth = AuthService(
        NS(token_refresh_buffer_minutes=5, auto_refresh_tokens=False),
        NS(),
        AuthVault(Fernet.generate_key().decode()),
    )

    def credentials(puuid):
        return auth.vault.encrypt(
            {
                "rso": _fake_jwt(sub=puuid, exp=int(time.time()) + 3600),
                "ent": "synthetic-entitlement",
            }
        )

    await Account.create(
        puuid="selected",
        user=owner,
        username="Selected#TEST",
        region="na",
        auth_blob=None if alert_login_valid else credentials("selected"),
    )
    linked = await Account.create(
        puuid="alert-account",
        user=owner,
        username="AlertOwner#TEST",
        region="na",
        auth_blob=credentials("alert-account") if alert_login_valid else None,
    )
    skin = Skin(str(UUID(int=1)), "synthetic-offer", "Synthetic skin", None, None)
    await Alert.create(account=linked, skin_uuid=skin.uuid)
    request = AsyncMock(
        return_value=HTTPResult(
            200,
            {
                "SkinsPanelLayout": {
                    "SingleItemOffersRemainingDurationInSeconds": 3600,
                    "SingleItemOffers": [skin.uuid],
                }
            },
        )
    )
    catalog = NS(get_skin=lambda _: skin, update_prices=lambda _: None)
    shop = ShopService(NS(use_shop_cache=False), NS(request=request), auth, catalog)
    cog = AlertsCog(
        _localized_bot(
            register_component=lambda *args: None,
            auth=auth,
            shop=shop,
            catalog=catalog,
            emoji_service=NS(skin_name=lambda name, tier: name),
        )
    )
    interaction = _localized_interaction(
        user=NS(id=owner.id, send=AsyncMock()),
        response=NS(defer=AsyncMock(), is_done=lambda: True),
        followup=NS(send=AsyncMock()),
    )
    await AlertsCog.testalerts.callback(cog, interaction)
    if alert_login_valid:
        request.assert_awaited_once()
        assert request.await_args.args[1].endswith("/storefront/alert-account")
        interaction.user.send.assert_awaited_once()
        assert (
            "AlertOwner#TEST"
            in interaction.user.send.await_args.kwargs["embed"].description
        )
        key = "test-alerts-sent"
    else:
        request.assert_not_awaited()
        interaction.user.send.assert_not_awaited()
        key = "error-riot-login-expired"
    sent = interaction.followup.send.await_args.kwargs
    assert sent["embed"].description == cog.bot.translator.text(interaction.locale, key)


@pytest.mark.usefixtures("backend_database")
async def test_alert_command_rejects_junk_and_accepts_uuid_or_exact_name(
    caplog,
) -> None:
    """Verify that junk creates no alert while a UUID or exact name does."""
    owner = await User.create(id=101)
    account = await Account.create(
        puuid="synthetic", user=owner, username="Player#TEST"
    )
    first = Skin(str(UUID(int=1)), "offer-1", "Synthetic Skin One", None, None)
    second = Skin(str(UUID(int=2)), "offer-2", "Synthetic Skin Two", None, None)
    catalog = CatalogService(NS())
    catalog.skins = {first.uuid: first, second.uuid: second}
    catalog._reindex()
    bot = _localized_bot(
        register_component=lambda *args: None,
        catalog=catalog,
        emoji_service=NS(
            skin_name=lambda name, _tier: f"<:tier_exclusive:1> {name}",
            skin_emoji=lambda _tier: "",
        ),
    )
    cog = AlertsCog(bot)

    def interaction() -> NS:
        """Build a deferred interaction whose follow-up response is available."""
        return _localized_interaction(
            user=NS(id=owner.id),
            response=NS(defer=AsyncMock(), is_done=lambda: True),
            followup=NS(send=AsyncMock()),
        )

    junk = interaction()
    await AlertsCog.alert.callback(cog, junk, "asdf")
    assert not await Alert.exists(account_id=account.puuid)
    assert junk.followup.send.await_args.kwargs["embed"].description == (
        bot.translator.text(junk.locale, "alert-skin-not-found")
    )

    by_uuid = interaction()
    await AlertsCog.alert.callback(cog, by_uuid, first.uuid)
    assert await Alert.exists(account_id=account.puuid, skin_uuid=first.uuid)

    by_name = interaction()
    with caplog.at_level(logging.INFO):
        await AlertsCog.alert.callback(cog, by_name, second.name.lower())
    assert await Alert.exists(account_id=account.puuid, skin_uuid=second.uuid)
    created_logs = [
        record.getMessage()
        for record in caplog.records
        if record.getMessage().startswith("Created alert")
    ]
    assert len(created_logs) == 1
    assert second.name in created_logs[0]
    assert "<:tier_exclusive:" not in created_logs[0]


@pytest.mark.usefixtures("backend_database")
async def test_testalerts_without_alert_sends_a_generic_dm() -> None:
    """DM delivery should be testable before the first alert exists."""
    bot = _localized_bot(register_component=lambda *args: None)
    interaction = _localized_interaction(
        user=NS(id=101, send=AsyncMock()),
        response=NS(defer=AsyncMock(), is_done=lambda: True),
        followup=NS(send=AsyncMock()),
    )

    await AlertsCog.testalerts.callback(AlertsCog(bot), interaction)

    assert interaction.user.send.await_args.kwargs["embed"].description == (
        bot.translator.text(interaction.locale, "test-alerts-generic-message")
    )
    assert interaction.followup.send.await_args.kwargs["embed"].description == (
        bot.translator.text(interaction.locale, "test-alerts-sent")
    )


@pytest.mark.usefixtures("backend_database")
async def test_alert_views_are_private() -> None:
    """Creating and listing alerts must not reveal a watchlist to the channel."""
    owner = await User.create(id=101, current_account_id="synthetic")
    await Account.create(puuid="synthetic", user=owner, username="Player#TEST")
    skin = Skin(str(UUID(int=1)), "offer", "Synthetic", None, None)
    bot = _localized_bot(
        register_component=lambda *args: None,
        config=NS(alerts_per_page=10),
        catalog=NS(
            get_skin=lambda _: skin,
            search_skins=lambda *args, **kwargs: [],
        ),
        emoji_service=NS(
            skin_name=lambda name, _tier: name,
            skin_emoji=lambda _tier: "",
        ),
    )
    cog = AlertsCog(bot)
    created = _localized_interaction(user=NS(id=owner.id))
    await AlertsCog.alert.callback(cog, created, skin.uuid)
    listed = _localized_interaction(user=NS(id=owner.id))
    await AlertsCog.alerts.callback(cog, listed)
    assert created.response.defer.await_args.kwargs["ephemeral"] is True
    assert listed.response.defer.await_args.kwargs["ephemeral"] is True
