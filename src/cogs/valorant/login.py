"""Private Riot sign-in flow using an authorization link and callback modal."""

from __future__ import annotations

import asyncio
import logging
from typing import Any
from weakref import WeakValueDictionary

import discord
from discord import app_commands
from discord.ext import commands

from ...bot import BotFraggBot
from ...monitoring import account_label, location_label, user_label
from ...views import OwnedActionButton
from ...views.ui import (
    embed,
    localized_embed,
    quota_error,
    translated,
    unexpected_error,
    view,
)


log = logging.getLogger(__name__)
_login_locks: WeakValueDictionary[int, asyncio.Lock] = WeakValueDictionary()


def _login_lock(user_id: int) -> asyncio.Lock:
    """Serialize one user's login submissions so quota checks stay atomic."""
    return _login_locks.setdefault(user_id, asyncio.Lock())


class LoginModal(discord.ui.Modal):
    """Collect the redirect URL returned after a user signs in with Riot."""

    def __init__(self, bot: BotFraggBot, locale: discord.Locale) -> None:
        """Set a five-minute timeout and retain the authentication service owner."""
        super().__init__(
            title=bot.translator.text(locale, "login-modal-title"), timeout=300
        )
        self.bot = bot
        self.callback_url: discord.ui.TextInput = discord.ui.TextInput(
            label=bot.translator.text(locale, "login-modal-label"),
            placeholder=bot.translator.text(locale, "login-modal-placeholder"),
            style=discord.TextStyle.paragraph,
            max_length=1800,
        )
        self.add_item(self.callback_url)

    async def interaction_check(self, interaction: discord.Interaction[Any]) -> bool:
        """Block this modal while maintenance or a moderation ban applies."""
        return await interaction.client.dev_notices.allow(interaction)

    async def on_submit(self, interaction: discord.Interaction[Any]) -> None:
        """Redeem the submitted callback and privately report the login result."""
        try:
            await interaction.response.defer(ephemeral=True, thinking=True)
            async with _login_lock(interaction.user.id):
                retry = self.bot.quotas.retry_after(
                    interaction.user.id, "login_attempt"
                )
                if retry is None:
                    retry = self.bot.quotas.retry_after(interaction.user.id, "login")
                if retry is not None:
                    log.info(
                        "Riot login blocked by quota for %s in %s",
                        user_label(interaction.user),
                        location_label(interaction),
                    )
                    await quota_error(interaction, retry)
                    return
                result = await self.bot.auth.redeem_callback(
                    interaction.user.id, str(self.callback_url)
                )
                if not result.success or result.account is None:
                    log.warning(
                        "Riot login failed for %s in %s: %s",
                        user_label(interaction.user),
                        location_label(interaction),
                        result.error_key or "login-failed",
                    )
                    self.bot.quotas.record(interaction.user.id, "login_attempt")
                    await interaction.followup.send(
                        embed=embed(
                            translated(
                                interaction,
                                result.error_key or "login-failed",
                                **result.error_arguments,
                            )
                        ),
                        ephemeral=True,
                    )
                    return
                self.bot.quotas.record(interaction.user.id, "login")
                log.info(
                    "Linked Riot account %s in region %s to %s in %s",
                    account_label(
                        getattr(result.account, "username", None),
                        getattr(result.account, "puuid", None),
                    ),
                    getattr(result.account, "region", None) or "unknown",
                    user_label(interaction.user),
                    location_label(interaction),
                )
                await interaction.followup.send(
                    embed=localized_embed(
                        interaction,
                        "login-success",
                        description_args={
                            "username": discord.utils.escape_markdown(
                                result.account.username
                            )
                        },
                    ),
                    view=view(
                        OwnedActionButton(
                            "shop_mode",
                            interaction.user.id,
                            f"daily,{result.account.puuid}",
                            label=translated(interaction, "login-open-shop-button"),
                            style=discord.ButtonStyle.primary,
                        )
                    ),
                    ephemeral=True,
                )
        finally:
            try:
                await interaction.client.dev_notices.deliver(interaction)
            except Exception:
                log.exception("Could not deliver the dev announcement")

    async def on_error(
        self,
        interaction: discord.Interaction,
        error: Exception,
        _item: discord.ui.Item | None = None,
        /,
    ) -> None:
        """Report unexpected login-form failures without exposing their details."""
        await unexpected_error(interaction, error)


class LoginCog(commands.Cog):
    """Start Riot sign-in and open the callback URL entry modal."""

    def __init__(self, bot: BotFraggBot) -> None:
        """Bind the bot and register the persistent login actions."""
        self.bot = bot
        bot.register_component("login_modal", self.login_modal)
        bot.register_component("login_start", self.login_start)

    @app_commands.command(
        name=app_commands.locale_str("login", key="command-login-name"),
        description=app_commands.locale_str(
            "Log in to your Riot account via browser.",
            key="command-login-description",
        ),
    )
    async def login(self, interaction: discord.Interaction) -> None:
        """Start a nonce-bound login; account creation limits belong to auth."""
        await self._send_login_instructions(interaction)

    async def login_start(self, interaction: discord.Interaction, _: str) -> None:
        """Reopen the login instructions from an expired-session notice."""
        await self._send_login_instructions(interaction)

    async def _send_login_instructions(self, interaction: discord.Interaction) -> None:
        """Send a fresh authorization link and the callback-paste controls privately."""
        await interaction.response.defer(thinking=True, ephemeral=True)
        log.info(
            "Started Riot login flow for %s in %s",
            user_label(interaction.user),
            location_label(interaction),
        )
        url = self.bot.auth.login_url(interaction.user.id)
        login_button: discord.ui.Button = discord.ui.Button(
            label=translated(interaction, "login-button"),
            url=url,
            style=discord.ButtonStyle.link,
        )
        paste_button = OwnedActionButton(
            "login_modal",
            interaction.user.id,
            label=translated(interaction, "login-paste-button"),
            style=discord.ButtonStyle.green,
        )
        instructions = "".join(
            translated(interaction, key) + separator
            for key, separator in (
                ("login-instructions", "\n\n"),
                ("login-instructions-step-1", "\n"),
                ("login-instructions-step-2", "\n"),
                ("login-instructions-step-3", "\n"),
                ("login-instructions-step-4", "\n\n"),
                ("login-security-notice", "\n\n"),
                ("login-source-notice", ""),
            )
        )
        await interaction.followup.send(
            embed=embed(
                instructions,
                title=translated(interaction, "login-instructions-title"),
            ),
            view=view(login_button, paste_button),
            ephemeral=True,
        )

    async def login_modal(self, interaction: discord.Interaction, _: str) -> None:
        """Open the modal where the caller pastes Riot's redirect URL."""
        await interaction.response.send_modal(LoginModal(self.bot, interaction.locale))


async def setup(bot: BotFraggBot) -> None:
    """Register the Riot login command and modal handler."""
    await bot.add_cog(LoginCog(bot))
