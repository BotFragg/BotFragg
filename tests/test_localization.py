"""Behavior and regression checks for localization."""

from __future__ import annotations

import base64
import json
from types import SimpleNamespace as NS
from unittest.mock import AsyncMock

import discord
import pytest
from cryptography.fernet import Fernet

from src.cogs.valorant.settings import SETTINGS, SettingsCog
from src.localization import BotFraggTranslator
from src.services.auth import AuthService
from src.services.crypto import AuthVault
from tests.helpers import _localized_bot, _localized_interaction


def token(**claims):
    payload = base64.urlsafe_b64encode(json.dumps(claims).encode()).decode().rstrip("=")
    return f"synthetic.{payload}.signature"


def test_locale_checker_rejects_sibling_command_name_collisions(tmp_path):
    """The normal locale checker must catch the audited registration collision."""
    from pathlib import Path

    from tools.check_locales import command_name_errors, source_command_names

    path = tmp_path / "el" / "messages.ftl"
    path.parent.mkdir()
    original = Path("locales/el/messages.ftl").read_text(encoding="utf-8")
    path.write_text(original, encoding="utf-8")
    scopes = source_command_names()
    assert command_name_errors(path, scopes) == []
    name = BotFraggTranslator().text("el", "command-alert-name")
    original = original.replace(
        "command-alerts-name = "
        + BotFraggTranslator().text("el", "command-alerts-name"),
        "command-alerts-name = " + name,
    )
    path.write_text(original, encoding="utf-8")
    assert len(command_name_errors(path, scopes)) == 1


def test_missing_locale_catalog_falls_back_to_english(tmp_path):
    """A locale without a catalog must fall back to the English catalog."""
    from pathlib import Path

    source = Path("locales/en-US/messages.ftl").read_text(encoding="utf-8")
    english = tmp_path / "en-US"
    english.mkdir()
    (english / "messages.ftl").write_text(source, encoding="utf-8")

    translator = BotFraggTranslator(tmp_path)

    assert translator.text("de", "command-alert-name") == "alert"


@pytest.mark.parametrize("field", ["access_token", "id_token", "refresh_token"])
async def test_malformed_callback_tokens_return_localized_error(field):
    vault = AuthVault(Fernet.generate_key().decode())
    request = AsyncMock()
    service = AuthService(NS(), NS(request=request), vault)
    service.login_url(101)
    nonce = service._pending_nonces[101][0]
    data = {
        "access_token": token(sub="synthetic"),
        "id_token": token(nonce=nonce),
        field: ["malformed"],
    }
    request.return_value = NS(status=200, data=data)
    result = await service.redeem_callback(
        101, "http://localhost/redirect?code=synthetic"
    )
    assert not result.success
    assert result.error_key == "error-riot-auth-temporarily-unavailable"
    assert request.await_count == 1


@pytest.mark.parametrize("callback", ["http://[", "http://[not-an-ip]/?code=synthetic"])
async def test_invalid_callback_url_returns_a_localized_failure(callback):
    auth = AuthService(NS(), NS(request=AsyncMock()), NS())
    auth.login_url(101)
    result = await auth.redeem_callback(101, callback)
    assert not result.success and result.error_key == "login-code-missing"
    assert 101 in auth._pending_nonces
    assert auth.http.request.await_count == 0


@pytest.mark.parametrize("field", list(SETTINGS))
@pytest.mark.parametrize("locale", list(discord.Locale))
async def test_settings_prompt_uses_the_interaction_locale(field, locale, monkeypatch):
    import src.cogs.valorant.settings as module

    monkeypatch.setattr(module, "get_user", AsyncMock(return_value=NS(id=101)))
    bot = NS(register_component=lambda *args: None, translator=BotFraggTranslator())
    interaction = NS(
        user=NS(id=101),
        client=bot,
        locale=locale,
        response=NS(defer=AsyncMock()),
        followup=NS(send=AsyncMock()),
    )
    english_label, key = SETTINGS[field]
    # discord.py's ChoiceTransformer returns the original registered Choice.
    choice = discord.app_commands.Choice(name=english_label, value=field)
    await SettingsCog.settings_set.callback(SettingsCog(bot), interaction, choice)
    sent = interaction.followup.send.call_args.kwargs
    localized_label = bot.translator.text(interaction.locale, key)
    assert localized_label in sent["embed"].description
    assert localized_label in sent["view"].children[0].item.placeholder


async def test_callback_without_a_code_is_a_localized_failure():
    auth = AuthService(NS(), NS(request=AsyncMock()), NS())
    result = await auth.redeem_callback(101, "http://localhost/redirect")
    assert result.error_key == "login-code-missing"
    assert auth.http.request.await_count == 0


async def test_settings_view_toggles_only_the_selected_preference(backend_database):
    from src.models import User

    owner = await User.create(id=101, daily_shop_enabled=True)
    handlers = {}
    cog = SettingsCog(_localized_bot(register_component=handlers.__setitem__))
    interaction = _localized_interaction(user=NS(id=owner.id))
    await SettingsCog.settings_view.callback(cog, interaction)
    sent = interaction.followup.send.await_args.kwargs
    assert sent["ephemeral"]

    async def choose(controls, value):
        menu = controls.children[0]
        assert menu.owner_id == owner.id
        interaction.message = NS(
            components=[discord.ActionRow(row) for row in controls.to_components()]
        )
        await handlers[menu.action](interaction, f"{menu.payload}|{value}")

    controls = sent["view"]
    assert "alert_all_accounts|true" in [
        o.value for o in controls.children[0].item.options
    ]
    await choose(controls, "alert_all_accounts|true")
    assert (await User.get(id=owner.id)).alert_all_accounts
    updated = interaction.edit_original_response.await_args.kwargs["view"]
    assert "alert_all_accounts|false" in [
        o.value for o in updated.children[0].item.options
    ]
    await choose(updated, "alert_all_accounts|true")
    assert interaction.edit_original_response.await_count == 1
    await choose(updated, "alert_all_accounts|false")
    current = await User.get(id=owner.id)
    assert not current.alert_all_accounts and current.daily_shop_enabled
    assert not current.others_can_view_shop


@pytest.mark.usefixtures("database")
async def test_setting_selected_persists_the_private_shop_choice():
    """The privacy select must store the chosen value, not its inverse."""
    from src.models import User

    await User.create(id=101)
    bot = NS(register_component=lambda *_args: None, translator=BotFraggTranslator())
    interaction = NS(
        user=NS(id=101),
        client=bot,
        locale=discord.Locale.american_english,
        response=NS(defer=AsyncMock(), is_done=lambda: True),
        followup=NS(send=AsyncMock()),
        edit_original_response=AsyncMock(),
    )
    cog = SettingsCog(bot)

    await cog.setting_selected(interaction, "others_can_view_shop|true")
    assert (await User.get(id=101)).others_can_view_shop is True

    await cog.setting_selected(interaction, "others_can_view_shop|false")
    assert (await User.get(id=101)).others_can_view_shop is False

    await cog.setting_selected(interaction, "unknown|true")
    assert (await User.get(id=101)).others_can_view_shop is False


def test_locale_checker_rejects_metadata_discord_would_refuse(tmp_path):
    """Command names and descriptions must fit Discord's limits before a sync."""
    from tools.check_locales import catalog_limit_errors

    path = tmp_path / "de" / "messages.ftl"
    path.parent.mkdir()
    path.write_text(
        "command-shop-name = shop\ncommand-shop-description = " + "x" * 101 + "\n",
        encoding="utf-8",
    )

    errors = catalog_limit_errors(
        path, ["command-shop-name", "command-shop-description"]
    )

    assert len(errors) == 1
    assert "command-shop-description" in errors[0]


@pytest.mark.parametrize(
    ("locale", "name"),
    [
        ("th", "ร้านค้า"),
        ("hi", "दुकान"),
    ],
)
def test_locale_checker_accepts_thai_and_devanagari_command_names(
    tmp_path, locale, name
):
    """Discord allows Thai and Devanagari combining marks in command names."""
    from tools.check_locales import catalog_limit_errors

    path = tmp_path / locale / "messages.ftl"
    path.parent.mkdir()
    path.write_text(
        f"command-shop-name = {name}\ncommand-shop-description = shop\n",
        encoding="utf-8",
    )

    assert (
        catalog_limit_errors(path, ["command-shop-name", "command-shop-description"])
        == []
    )


@pytest.mark.parametrize("name", ["Shop", " Shop"])
def test_locale_checker_rejects_invalid_command_names(tmp_path, name):
    """Command names must be lowercase and have no surrounding whitespace."""
    from tools.check_locales import catalog_limit_errors

    path = tmp_path / "de" / "messages.ftl"
    path.parent.mkdir()
    path.write_text(
        f"command-shop-name = {name}\ncommand-shop-description = shop\n",
        encoding="utf-8",
    )

    errors = catalog_limit_errors(
        path, ["command-shop-name", "command-shop-description"]
    )

    assert len(errors) == 1
    assert "command-shop-name" in errors[0]


def test_locale_checker_rejects_missing_catalogs(tmp_path):
    """Every supported Discord locale must have a catalog file."""
    from tools.check_locales import missing_locale_codes

    (tmp_path / "en-US").mkdir()
    (tmp_path / "en-US" / "messages.ftl").write_text("", encoding="utf-8")

    catalogs = list(tmp_path.glob("*/messages.ftl"))

    assert missing_locale_codes(catalogs, {"en-US"}) == []
    assert missing_locale_codes(catalogs, {"en-US", "hi"}) == ["hi"]


def test_localization_diagnostics_keep_their_message_key():
    """The privacy filter must not redact a message key in log text."""
    from src.monitoring import _scrub

    text = "could not format 'alerts-title' for de"
    assert _scrub(text) == text
