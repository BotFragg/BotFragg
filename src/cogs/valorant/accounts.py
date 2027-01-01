"""Slash commands for selecting, listing, and paging through linked accounts."""

from __future__ import annotations

import logging

import discord
from discord import app_commands
from discord.ext import commands

from ...bot import BotFraggBot
from ...models import Account, User
from ...monitoring import account_label, location_label, user_label
from ...services.accounts import (
    get_user,
    list_accounts,
    resolve_account,
    select_account,
)
from ...views import OwnedActionButton, OwnedSelect, select_custom_id, selected_values
from ...views.ui import (
    EmbedMessage,
    _account_display_name,
    _mask_ign,
    account_autocomplete_choices,
    embed,
    error,
    info,
    translated,
    view,
)


log = logging.getLogger(__name__)
ACCOUNTS_PER_PAGE = 25


class AccountsCog(commands.Cog):
    """Present a user's linked Riot accounts and handle account selection."""

    def __init__(self, bot: BotFraggBot) -> None:
        """Register persistent pagination and account selection controls."""
        self.bot = bot
        bot.register_component("accounts_page", self.accounts_page)
        bot.register_component("accounts_select", self.accounts_page)

    async def account_autocomplete(
        self, interaction: discord.Interaction, current: str
    ) -> list[app_commands.Choice[str]]:
        """Return up to 25 of the caller's accounts matching the typed name."""
        return account_autocomplete_choices(
            await list_accounts(interaction.user.id), current
        )

    def _accounts_view(
        self,
        user: User,
        accounts: list[Account],
        locale: discord.Locale,
        page: int = 0,
        *,
        hide_ign: bool = False,
    ) -> tuple[discord.Embed, discord.ui.View | None]:
        """Use the same page, name visibility and selection for the list and menu."""
        translator = self.bot.translator
        pages = max(1, (len(accounts) + ACCOUNTS_PER_PAGE - 1) // ACCOUNTS_PER_PAGE)
        page %= pages
        title = translator.text(locale, "accounts-title")
        start = page * ACCOUNTS_PER_PAGE
        entries = []
        options = []
        for index, account in enumerate(
            accounts[start : start + ACCOUNTS_PER_PAGE], start + 1
        ):
            name = account.username or translator.text(locale, "account-no-username")
            if hide_ign:
                name = _mask_ign(name)
            selected = account.puuid == user.current_account_id
            options.append(
                discord.SelectOption(
                    label=f"{index}. {name}"[:100],
                    value=account.puuid,
                    default=selected,
                )
            )
            username = discord.utils.escape_markdown(name)
            if selected:
                username = f"**{username}**"
            entries.append(
                translator.text(
                    locale, "accounts-entry", number=index, username=username
                )
            )
        result = embed("\n".join(entries), title=title)
        if len(accounts) < 2:
            return result, None
        controls = view(
            OwnedSelect(
                "accounts_select",
                user.id,
                str(page),
                placeholder=translator.text(locale, "shop-account-select-placeholder"),
                options=options,
            )
        )
        if pages > 1:
            result.set_footer(
                text=translator.text(
                    locale, "accounts-page", page=page + 1, pages=pages
                )
            )
            controls.add_item(
                OwnedActionButton("accounts_page", user.id, str(page - 1), emoji="◀")
            )
            controls.add_item(
                OwnedActionButton("accounts_page", user.id, str(page + 1), emoji="▶")
            )
        return result, controls

    @app_commands.command(
        name=app_commands.locale_str("account", key="command-account-name"),
        description=app_commands.locale_str(
            "Switch the VALORANT account you are currently using",
            key="command-account-description",
        ),
    )
    @app_commands.rename(
        account=app_commands.locale_str("account", key="option-account-account-name")
    )
    @app_commands.describe(
        account=app_commands.locale_str(
            "Linked VALORANT account to switch to",
            key="option-account-account-description",
        )
    )
    @app_commands.autocomplete(account=account_autocomplete)
    async def account(self, interaction: discord.Interaction, account: str) -> None:
        """Switch the caller's active account using an autocomplete selection."""
        await interaction.response.defer(thinking=True)
        accounts = await list_accounts(interaction.user.id)
        target = await resolve_account(interaction.user.id, account, accounts=accounts)
        if not accounts or not target:
            await error(
                interaction,
                "account-not-found",
            )
            return
        user = await get_user(interaction.user.id)
        if not user:
            await error(interaction, "error-not-registered")
            return
        already_selected = user.current_account_id == target.puuid
        if not already_selected:
            try:
                await select_account(interaction.user.id, target)
            except ValueError:
                await error(interaction, "account-not-found")
                return
        target = await target.persisted_row().select_related("user").get_or_none()
        if not target:
            await error(interaction, "account-not-found")
            return
        username = _account_display_name(target.username, hide_ign=target.user.hide_ign)
        if already_selected:
            await info(interaction, "account-already-selected", username=username)
            return
        log.info(
            "Switched active Riot account for %s in %s to %s in region %s",
            user_label(interaction.user),
            location_label(interaction),
            account_label(
                getattr(target, "username", None), getattr(target, "puuid", None)
            ),
            getattr(target, "region", None) or "unknown",
        )
        number = next(
            index
            for index, item in enumerate(accounts, 1)
            if item.puuid == target.puuid
        )
        await interaction.followup.send(
            embed=embed(
                translated(
                    interaction,
                    "account-switched",
                    number=number,
                    username=username,
                )
            )
        )

    @app_commands.command(
        name=app_commands.locale_str("accounts", key="command-accounts-name"),
        description=app_commands.locale_str(
            "Show all of your VALORANT accounts",
            key="command-accounts-description",
        ),
    )
    async def accounts(self, interaction: discord.Interaction) -> None:
        """Show the caller's accounts privately when their name-hiding preference is on."""
        original_user = await get_user(interaction.user.id)
        ephemeral = bool(original_user and original_user.hide_ign)
        await interaction.response.defer(thinking=True, ephemeral=ephemeral)
        accounts = await list_accounts(interaction.user.id)
        user = await get_user(interaction.user.id)
        if (
            not original_user
            or not user
            or user.created_at != original_user.created_at
            or not accounts
        ):
            await error(interaction, "error-not-registered")
            return
        # The first followup inherits the visibility accepted by defer.
        hide_ign = user.hide_ign and not ephemeral
        card, controls = self._accounts_view(
            user, accounts, interaction.locale, hide_ign=hide_ign
        )
        kwargs: EmbedMessage = {"embed": card, "ephemeral": ephemeral}
        if controls is not None:
            kwargs["view"] = controls
        await interaction.followup.send(**kwargs)

    async def accounts_page(
        self, interaction: discord.Interaction, payload: str
    ) -> None:
        """Switch or page through owned accounts, respecting current name privacy."""
        # Read before acknowledging: this row is the baseline the privacy recheck
        # below compares against, so it must predate the deferred work.
        original_user = await get_user(interaction.user.id)
        await interaction.response.defer()
        raw_page, selecting, puuid = payload.partition("|")
        try:
            page = int(raw_page)
        except ValueError:
            await error(interaction, "accounts-page-invalid")
            return
        accounts = await list_accounts(interaction.user.id)
        user = await get_user(interaction.user.id)
        if (
            not original_user
            or not user
            or user.created_at != original_user.created_at
            or not accounts
        ):
            await error(interaction, "accounts-none-left")
            return
        if selecting:
            menu = select_custom_id("accounts_select", user.id, raw_page)
            target = next((a for a in accounts if a.puuid == puuid), None)
            if target is None or puuid not in selected_values(interaction, menu):
                await error(interaction, "account-not-found")
                return
            try:
                await select_account(user.id, target)
            except ValueError:
                await error(interaction, "account-not-found")
                return
            user = await get_user(interaction.user.id)
            if not user or user.created_at != original_user.created_at:
                await error(interaction, "accounts-none-left")
                return
        card, controls = self._accounts_view(user, accounts, interaction.locale, page)
        if user.hide_ign and (
            interaction.message is None or not interaction.message.flags.ephemeral
        ):
            kwargs: EmbedMessage = {"embed": card, "ephemeral": True}
            if controls is not None:
                kwargs["view"] = controls
            await interaction.followup.send(**kwargs)
        else:
            await interaction.edit_original_response(embed=card, view=controls)


async def setup(bot: BotFraggBot) -> None:
    """Register the linked-account commands and component handlers."""
    await bot.add_cog(AccountsCog(bot))
