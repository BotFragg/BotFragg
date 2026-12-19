"""Commands for clearing Riot credentials or deleting stored account data."""

from __future__ import annotations

import logging

import discord
from discord import app_commands
from discord.ext import commands

from ...bot import BotFraggBot
from ...monitoring import account_label, location_label, user_label
from ...services.accounts import delete_user_data, list_accounts, resolve_account
from ...views.ui import account_autocomplete_choices, error, localized_embed


log = logging.getLogger(__name__)


class LogoutCog(commands.Cog):
    """Let users disconnect Riot credentials or delete their account data."""

    def __init__(self, bot: BotFraggBot) -> None:
        """Bind the bot's account, authentication, and storefront services."""
        self.bot = bot

    async def account_autocomplete(
        self, interaction: discord.Interaction, current: str
    ) -> list[app_commands.Choice[str]]:
        """Return the caller's linked accounts for the logout command."""
        return account_autocomplete_choices(
            await list_accounts(interaction.user.id), current
        )

    @app_commands.command(
        name=app_commands.locale_str("logout", key="command-logout-name"),
        description=app_commands.locale_str(
            "Delete credentials but keep alerts and settings.",
            key="command-logout-description",
        ),
    )
    @app_commands.rename(
        account=app_commands.locale_str("account", key="option-logout-account-name")
    )
    @app_commands.describe(
        account=app_commands.locale_str(
            "Linked VALORANT account to log out from",
            key="option-logout-account-description",
        )
    )
    @app_commands.autocomplete(account=account_autocomplete)
    async def logout(
        self, interaction: discord.Interaction, account: str | None = None
    ) -> None:
        """Clear Riot credentials for one linked account while preserving its settings."""
        await interaction.response.defer(thinking=True, ephemeral=True)
        target = await resolve_account(interaction.user.id, account)
        if not target:
            await error(interaction, "logout-account-not-found")
            return
        # Cancel a login already in flight so it cannot store credentials after this.
        # shortcut: this also cancels a concurrent login for the caller's other
        # accounts; scope it per account if users report lost logins.
        async with self.bot.auth.cancel_logins(interaction.user.id):
            await self.bot.auth.clear_credentials(target)
            # A cache hit is served without credentials, so drop the account's entry.
            await self.bot.shop.clear_cached_storefront(target.puuid)
            self.bot.crosshair.invalidate(target.puuid)
        log.info(
            "Logged out Riot account %s in region %s for %s in %s",
            account_label(
                getattr(target, "username", None), getattr(target, "puuid", None)
            ),
            getattr(target, "region", None) or "unknown",
            user_label(interaction.user),
            location_label(interaction),
        )
        await interaction.followup.send(
            embed=localized_embed(
                interaction,
                "logout-success",
                description_args={
                    "username": discord.utils.escape_markdown(target.username)
                },
            ),
            ephemeral=True,
        )

    @app_commands.command(
        name=app_commands.locale_str("deletedata", key="command-deletedata-name"),
        description=app_commands.locale_str(
            "Permanently delete your BotFragg account and data.",
            key="command-deletedata-description",
        ),
    )
    @app_commands.rename(
        confirm=app_commands.locale_str("confirm", key="option-deletedata-confirm-name")
    )
    @app_commands.describe(
        confirm=app_commands.locale_str(
            "Confirm permanent deletion of your data",
            key="option-deletedata-confirm-description",
        )
    )
    async def deletedata(self, interaction: discord.Interaction, confirm: bool) -> None:
        """Permanently delete the caller's account data and clear cached storefronts."""
        await interaction.response.defer(thinking=True, ephemeral=True)
        if not confirm:
            await error(
                interaction,
                "deletedata-confirm-required",
            )
            return
        async with self.bot.auth.cancel_logins(interaction.user.id):
            account_ids = [
                account.puuid for account in await list_accounts(interaction.user.id)
            ]
            deleted = await delete_user_data(interaction.user.id)
        if not deleted:
            log.info(
                "No BotFragg data to delete for %s in %s",
                user_label(interaction.user),
                location_label(interaction),
            )
            await error(
                interaction,
                "deletedata-no-data",
                days=self.bot.config.analytics_retention_days,
            )
            return
        for account_id in account_ids:
            await self.bot.shop.clear_cached_storefront(account_id)
        log.info(
            "Deleted BotFragg data for %s in %s with %d linked accounts",
            user_label(interaction.user),
            location_label(interaction),
            len(account_ids),
        )
        await interaction.followup.send(
            embed=localized_embed(
                interaction,
                "deletedata-success",
                description_args={"days": self.bot.config.analytics_retention_days},
            ),
            ephemeral=True,
        )


async def setup(bot: BotFraggBot) -> None:
    """Register the account logout and account-data deletion commands."""
    await bot.add_cog(LogoutCog(bot))
