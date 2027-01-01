"""Commands for creating, viewing, removing, and testing skin alerts."""

from __future__ import annotations

import logging
from itertools import batched
from uuid import UUID

import discord
from discord import app_commands
from discord.ext import commands

from ...bot import BotFraggBot
from ...monitoring import account_label, location_label, user_label
from ...services.accounts import get_user, list_accounts, selected_account
from ...services.alerts import (
    ALL_ACCOUNTS,
    create_skin_alerts,
    first_alert,
    list_alerts_page,
    remove_alert,
)
from ...services.auth import AuthenticationRequiredError
from ...services.catalog import Skin
from ...services.http import DISCORD_HTTP_ERRORS, HTTPFailureError
from ...services.quotas import QuotaExceededError
from ...services.shop import ShopUnavailableError
from ...views import OwnedActionButton, timestamp
from ...views.components import without_clicked_button
from ...views.ui import (
    EmbedMessage,
    account_autocomplete_choices,
    embed,
    error,
    info,
    quota_error,
    translated,
    view,
)


log = logging.getLogger(__name__)
# Marks a remove payload that refreshes from an alert ID instead of a page number.
# It must not contain ':' because persistent custom IDs cannot carry one.
ANCHOR_PREFIX = "anchor_"


class AlertsCog(commands.Cog):
    """Manage owner-scoped alert records and their persistent Discord controls."""

    def __init__(self, bot: BotFraggBot) -> None:
        """Bind the bot and register persistent alert-management actions."""
        self.bot = bot
        bot.register_component("remove_alert", self.remove_alert)
        bot.register_component("alert_page", self.alert_page)

    async def skin_autocomplete(
        self, interaction: discord.Interaction, current: str
    ) -> list[app_commands.Choice[str]]:
        """Return catalog skin matches suitable for Discord's autocomplete limit."""
        return [
            app_commands.Choice(
                name=(
                    skin.name_for(interaction.locale)
                    or self.bot.translator.text(interaction.locale, "common-unknown")
                )[:100],
                value=skin.uuid,
            )
            for skin in self.bot.catalog.search_skins(
                current or "a", locale=interaction.locale
            )
        ][:25]

    async def account_autocomplete(
        self, interaction: discord.Interaction, current: str
    ) -> list[app_commands.Choice[str]]:
        """Offer the caller's linked accounts and a one-time all-accounts choice."""
        choices = account_autocomplete_choices(
            await list_accounts(interaction.user.id), current
        )
        label = translated(interaction, "alert-all-accounts")
        if current.casefold() in label.casefold() or current.casefold() == ALL_ACCOUNTS:
            choices.insert(0, app_commands.Choice(name=label, value=ALL_ACCOUNTS))
        return choices[:25]

    @app_commands.command(
        name=app_commands.locale_str("alert", key="command-alert-name"),
        description=app_commands.locale_str(
            "Add a skin alert delivered by DM", key="command-alert-description"
        ),
    )
    @app_commands.rename(
        skin=app_commands.locale_str("skin", key="option-alert-skin-name"),
        account=app_commands.locale_str("account", key="option-alert-account-name"),
    )
    @app_commands.describe(
        skin=app_commands.locale_str(
            "Skin to receive an alert for",
            key="option-alert-skin-description",
        ),
        account=app_commands.locale_str(
            "Choose a linked account or all accounts. Leave blank to use your settings.",
            key="option-alert-account-description",
        ),
    )
    @app_commands.autocomplete(skin=skin_autocomplete, account=account_autocomplete)
    async def alert(
        self, interaction: discord.Interaction, skin: str, account: str | None = None
    ) -> None:
        """Add a skin alert for the requested account or the user's saved default."""
        await interaction.response.defer(thinking=True, ephemeral=True)
        user = await get_user(interaction.user.id)
        if not user:
            await error(interaction, "error-not-registered")
            return
        item = self.bot.catalog.get_skin(skin)
        if not item:
            matches = self.bot.catalog.search_skins(
                skin, locale=interaction.locale, limit=1, min_score=100
            )
            item = matches[0] if matches else None
        if not item:
            await error(interaction, "alert-skin-not-found")
            return
        try:
            added = await create_skin_alerts(user, UUID(item.uuid), account)
        except ValueError:
            await error(
                interaction,
                "account-not-found" if account is not None else "error-not-registered",
            )
            return
        if not added:
            await info(
                interaction,
                "alert-already-exists",
                skin=self._skin_display_name(item, interaction.locale),
            )
            return
        remove = translated(interaction, "alerts-remove-button")
        # Discord accepts five rows of five buttons per message.
        for batch in batched(added, 25, strict=False):
            card = self._created_embed(item, interaction.locale)
            controls = view()
            names = []
            for alert in batch:
                target = alert.account
                log.info(
                    "Created alert %d for %s in %s: skin %s (%s) by %s",
                    alert.id,
                    account_label(target.username, target.puuid),
                    location_label(interaction),
                    self._skin_name(item, interaction.locale),
                    item.uuid,
                    user_label(interaction.user),
                )
                names.append(f"• {discord.utils.escape_markdown(target.username)}")
                label = remove if len(added) == 1 else f"{remove} · {target.username}"
                controls.add_item(
                    OwnedActionButton(
                        "remove_alert",
                        user.id,
                        str(alert.id),
                        label=label[:80],
                        style=discord.ButtonStyle.danger,
                    )
                )
            card.description = (f"{card.description}\n\n" + "\n".join(names))[:4096]
            await interaction.followup.send(embed=card, view=controls, ephemeral=True)

    @app_commands.command(
        name=app_commands.locale_str("alerts", key="command-alerts-name"),
        description=app_commands.locale_str(
            "Manage your active DM alerts", key="command-alerts-description"
        ),
    )
    async def alerts(self, interaction: discord.Interaction) -> None:
        """Show the caller's paginated alerts and owner-bound management controls."""
        await interaction.response.defer(thinking=True, ephemeral=True)
        if not await selected_account(interaction.user.id):
            await error(interaction, "error-not-registered")
            return
        card, controls = await self.manager_view(
            interaction.user.id, 0, interaction.locale
        )
        kwargs: EmbedMessage = {"embed": card}
        if controls is not None:
            kwargs["view"] = controls
        await interaction.followup.send(**kwargs)

    def _created_embed(self, skin: Skin, locale: discord.Locale) -> discord.Embed:
        """Build the confirmation card for a newly created skin alert."""
        card = embed(
            self.bot.translator.text(
                locale, "alert-created", skin=self._skin_display_name(skin, locale)
            )
        )
        if skin.icon:
            card.url = skin.icon
            card.set_thumbnail(url=skin.icon)
        return card

    def _skin_name(self, skin: Skin | None, locale: discord.Locale) -> str:
        """Return the plain localized skin name without its tier emoji."""
        if skin is None:
            return self.bot.translator.text(locale, "alert-unknown-skin")
        return skin.name_for(locale) or self.bot.translator.text(
            locale, "alert-unknown-skin"
        )

    def _skin_display_name(self, skin: Skin | None, locale: discord.Locale) -> str:
        """Return a skin name prefixed with its tier emoji, if one exists."""
        if skin is None:
            return self.bot.translator.text(locale, "alert-unknown-skin")
        return self.bot.emoji_service.skin_name(
            self._skin_name(skin, locale), skin.tier_uuid
        )

    def _skin_emoji(self, skin: Skin | None) -> str | None:
        """Return a button emoji for a skin tier when one is available."""
        if skin is None:
            return None
        return self.bot.emoji_service.skin_emoji(skin.tier_uuid) or None

    async def manager_view(
        self,
        user_id: int,
        page: int,
        locale: discord.Locale,
        *,
        anchor_id: int | None = None,
        forward: bool = True,
        inclusive: bool = False,
    ) -> tuple[discord.Embed, discord.ui.View | None]:
        """Render one alert page with per-alert removal and optional page controls."""
        page_data = await list_alerts_page(
            user_id,
            page,
            self.bot.config.alerts_per_page,
            anchor_id=anchor_id,
            forward=forward,
            inclusive=inclusive,
        )
        if not page_data.total or not page_data.alerts:
            return (
                embed(message=self.bot.translator.text(locale, "alerts-empty")),
                None,
            )
        visible = page_data.alerts
        lines: list[str] = []
        controls = view()
        for number, alert in enumerate(visible, page_data.start):
            skin = self.bot.catalog.get_skin(str(alert.skin_uuid))
            lines.append(
                self.bot.translator.text(
                    locale,
                    "alerts-list-entry",
                    number=number,
                    name=self._skin_display_name(skin, locale),
                    username=discord.utils.escape_markdown(alert.account.username),
                )
            )
            controls.add_item(
                OwnedActionButton(
                    "remove_alert",
                    user_id,
                    # Anchor the refresh to this window's first alert, not a page
                    # number: a removed alert shifts every offset below it.
                    f"{alert.id},{ANCHOR_PREFIX}{visible[0].id}",
                    label=f"{number}. {self._skin_name(skin, locale)}"[:80],
                    emoji=self._skin_emoji(skin),
                    style=discord.ButtonStyle.danger,
                )
            )
        card = embed(
            "\n".join(lines),
            title=self.bot.translator.text(locale, "alerts-title"),
        )
        if (
            page_data.total == 1
            and (skin := self.bot.catalog.get_skin(str(visible[0].skin_uuid)))
            and skin.icon
        ):
            card.set_thumbnail(url=skin.icon)
        if page_data.pages > 1:
            controls.add_item(
                OwnedActionButton(
                    "alert_page", user_id, f"prev,{visible[0].id}", emoji="◀"
                )
            )
            controls.add_item(
                OwnedActionButton(
                    "alert_page", user_id, f"next,{visible[-1].id}", emoji="▶"
                )
            )
        return card, controls

    async def remove_alert(
        self, interaction: discord.Interaction, payload: str
    ) -> None:
        """Remove the selected owner-scoped alert and refresh or dismiss its controls."""
        await interaction.response.defer()
        raw_id, separator, raw_page = payload.partition(",")
        try:
            alert_id = int(raw_id)
        except ValueError:
            await error(interaction, "alert-control-invalid")
            return
        page: int | None = None
        anchor_id: int | None = None
        if separator:
            if raw_page.startswith(ANCHOR_PREFIX):
                try:
                    anchor_id = int(raw_page.removeprefix(ANCHOR_PREFIX))
                except ValueError:
                    anchor_id = None
            else:
                try:
                    # Older messages carried the page number.
                    page = int(raw_page)
                except ValueError:
                    page = None
        alert = await remove_alert(interaction.user.id, alert_id)
        if not alert:
            await error(interaction, "alert-no-longer-exists")
            return
        skin = self.bot.catalog.get_skin(str(alert.skin_uuid))
        log.info(
            "Removed alert %d for Riot account %s in %s: skin %s by %s",
            alert.id,
            account_label(
                getattr(alert.account, "username", None),
                getattr(alert.account, "puuid", None),
            ),
            location_label(interaction),
            self._skin_name(skin, interaction.locale) if skin else str(alert.skin_uuid),
            user_label(interaction.user),
        )
        if anchor_id is not None:
            card, controls = await self.manager_view(
                interaction.user.id,
                0,
                interaction.locale,
                anchor_id=anchor_id,
                forward=True,
                inclusive=True,
            )
            await interaction.edit_original_response(embed=card, view=controls)
            return
        if page is not None:
            card, controls = await self.manager_view(
                interaction.user.id, page, interaction.locale
            )
            await interaction.edit_original_response(embed=card, view=controls)
            return
        await interaction.edit_original_response(
            view=without_clicked_button(interaction)
        )
        removed = self.bot.translator.text(
            interaction.locale,
            "alert-removed",
            skin=self._skin_display_name(skin, interaction.locale)
            if skin
            else translated(interaction, "alert-that-skin"),
        )
        await interaction.followup.send(
            embed=embed(
                f"{removed}\n\n• {discord.utils.escape_markdown(alert.account.username)}"
            ),
            ephemeral=True,
        )

    async def alert_page(self, interaction: discord.Interaction, payload: str) -> None:
        """Validate a page payload and update the alert-management message."""
        await interaction.response.defer()
        try:
            # Older messages carry a page index only, including negative wraps.
            legacy_page = int(payload)
        except ValueError:
            legacy_page = None
        if legacy_page is not None:
            card, controls = await self.manager_view(
                interaction.user.id, legacy_page, interaction.locale
            )
        else:
            direction, _, raw_id = payload.partition(",")
            try:
                anchor_id = int(raw_id)
            except ValueError:
                anchor_id = 0
            if direction not in {"next", "prev"} or anchor_id < 1:
                await error(interaction, "alert-page-invalid")
                return
            card, controls = await self.manager_view(
                interaction.user.id,
                0,
                interaction.locale,
                anchor_id=anchor_id,
                forward=direction == "next",
            )
        await interaction.edit_original_response(embed=card, view=controls)

    @app_commands.command(
        name=app_commands.locale_str("testalerts", key="command-testalerts-name"),
        description=app_commands.locale_str(
            "Test whether I can deliver alert DMs",
            key="command-testalerts-description",
        ),
    )
    async def testalerts(self, interaction: discord.Interaction) -> None:
        """Send a test DM, using the caller's live alert when one exists."""
        await interaction.response.defer(thinking=True, ephemeral=True)
        alert = await first_alert(interaction.user.id)
        if alert is None:
            try:
                await interaction.user.send(
                    embed=embed(translated(interaction, "test-alerts-generic-message"))
                )
            except DISCORD_HTTP_ERRORS:
                log.warning(
                    "Could not send test alert DM to %s in %s",
                    user_label(interaction.user),
                    location_label(interaction),
                    exc_info=True,
                )
                await error(interaction, "test-alerts-dm-failed")
                return
            log.info(
                "Sent test alert DM to %s in %s",
                user_label(interaction.user),
                location_label(interaction),
            )
            await interaction.followup.send(
                embed=embed(translated(interaction, "test-alerts-sent")),
                ephemeral=True,
            )
            return
        try:
            auth = await self.bot.auth.ensure(alert.account)
        except HTTPFailureError:
            await error(
                interaction,
                "error-riot-auth-temporarily-unavailable",
            )
            return
        if not auth.success:
            await error(interaction, "error-riot-login-expired")
            return
        try:
            shop = await self.bot.shop.storefront(
                alert.account, quota_user_id=interaction.user.id
            )
        except QuotaExceededError as exc:
            await quota_error(interaction, exc.retry_after)
            return
        except ShopUnavailableError:
            await error(
                interaction,
                "error-riot-services-unavailable",
            )
            return
        except AuthenticationRequiredError:
            await error(interaction, "error-riot-login-expired")
            return
        alert = (
            await alert.persisted_row()
            .filter(account__user_id=interaction.user.id)
            .select_related("account")
            .get_or_none()
        )
        if alert is None:
            await error(interaction, "error-account-unavailable")
            return
        skin = self.bot.catalog.get_skin(str(alert.skin_uuid))
        if not skin:
            await error(interaction, "alert-skin-no-longer-in-catalog")
            return
        card = embed(
            self.bot.translator.text(
                interaction.locale,
                "alert-test-message",
                skin=self._skin_display_name(skin, interaction.locale),
                username=discord.utils.escape_markdown(alert.account.username),
                timestamp=timestamp(shop.expires),
            ),
        )
        if skin.icon:
            card.set_thumbnail(url=skin.icon)
        try:
            await interaction.user.send(
                embed=card,
                view=view(
                    OwnedActionButton(
                        "remove_alert",
                        interaction.user.id,
                        str(alert.id),
                        label=translated(interaction, "alerts-remove-button"),
                        style=discord.ButtonStyle.danger,
                    )
                ),
            )
        except DISCORD_HTTP_ERRORS:
            log.warning(
                "Could not send test alert DM for Riot account %s to %s in %s",
                account_label(
                    getattr(alert.account, "username", None),
                    getattr(alert.account, "puuid", None),
                ),
                user_label(interaction.user),
                location_label(interaction),
                exc_info=True,
            )
            await error(interaction, "test-alerts-dm-failed")
            return
        log.info(
            "Sent test alert DM to %s in %s",
            user_label(interaction.user),
            location_label(interaction),
        )
        await interaction.followup.send(
            embed=embed(translated(interaction, "test-alerts-sent")),
            ephemeral=True,
        )


async def setup(bot: BotFraggBot) -> None:
    """Register the skin-alert commands and their persistent handlers."""
    await bot.add_cog(AlertsCog(bot))
