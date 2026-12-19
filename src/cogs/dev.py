"""Owner-only operational commands for notices, cache refreshes, and diagnostics."""

from __future__ import annotations

import contextlib
import logging
from time import monotonic
from typing import cast

import discord
from discord import app_commands
from discord.ext import commands

from ..bot import BotFraggBot
from ..models import User
from ..monitoring import location_label, user_label
from ..services.analytics import command_stats
from ..services.dev_notices import READ_ACTION
from ..services.http import DISCORD_HTTP_ERRORS
from ..services.moderation import compile_custom_pattern
from ..views import timestamp
from ..views.ui import embed, error, info, translated


log = logging.getLogger(__name__)


class DevCog(commands.Cog):
    """Owner-only maintenance, announcement, cache, and diagnostic controls."""

    dev = app_commands.Group(
        name="dev", description="Owner-only BotFragg operational controls"
    )

    def __init__(self, bot: BotFraggBot) -> None:
        """Bind the running bot and register the announcement read button."""
        self.bot = bot
        bot.register_component(READ_ACTION, self.announcement_read)

    async def _owner_only(self, interaction: discord.Interaction) -> bool:
        """Authorize the bot owner and privately reject all other callers."""
        if await self.bot.is_owner(cast("discord.abc.User", interaction.user)):
            return True
        await error(interaction, "staff-owner-only")
        return False

    @dev.command(
        name="maintenance",
        description="Enable or disable the private maintenance notice",
        extras={"owner_only": True},
    )
    @app_commands.describe(
        enabled="Whether maintenance mode blocks every interaction",
        reason="Optional explanation shown to blocked users",
    )
    async def maintenance(
        self,
        interaction: discord.Interaction,
        enabled: bool,
        reason: app_commands.Range[str, 1, 500] | None = None,
    ) -> None:
        """Persist the maintenance state and reply with the new state."""
        if not await self._owner_only(interaction):
            return
        try:
            await self.bot.dev_notices.set_maintenance(
                enabled=enabled, reason=reason, updated_by=interaction.user.id
            )
        except Exception:
            log.exception("Could not persist the maintenance state")
            await error(interaction, "dev-write-failed")
            return
        log.info(
            "Set maintenance enabled=%s by %s in %s reason=%r",
            enabled,
            user_label(interaction.user),
            location_label(interaction),
            reason,
        )
        card = embed(
            translated(
                interaction,
                "dev-maintenance-enabled" if enabled else "dev-maintenance-disabled",
            ),
            title=translated(interaction, "dev-maintenance-title"),
        )
        if enabled and reason:
            card.add_field(
                name=translated(interaction, "dev-maintenance-reason"),
                value=reason,
                inline=False,
            )
        await interaction.response.send_message(embed=card, ephemeral=True)

    @dev.command(
        name="announce",
        description="Publish an announcement to every user until it is read",
        extras={"owner_only": True},
    )
    @app_commands.describe(text="Announcement text delivered privately")
    async def announce(
        self,
        interaction: discord.Interaction,
        text: app_commands.Range[str, 1, 2000],
    ) -> None:
        """Publish an announcement and reply with its identifier."""
        if not await self._owner_only(interaction):
            return
        try:
            announcement = await self.bot.dev_notices.publish(
                text, created_by=interaction.user.id
            )
        except Exception:
            log.exception("Could not publish the dev announcement")
            await error(interaction, "dev-write-failed")
            return
        log.info(
            "Published dev announcement %d by %s in %s (%d characters)",
            announcement.id,
            user_label(interaction.user),
            location_label(interaction),
            len(text),
        )
        card = embed(
            translated(interaction, "dev-announcement-published", id=announcement.id),
            title=translated(interaction, "dev-announcement-title"),
        )
        await interaction.response.send_message(embed=card, ephemeral=True)

    @dev.command(
        name="sync-cache",
        description="Refresh the VALORANT catalog and clear shop caches",
        extras={"owner_only": True},
    )
    async def sync_cache(self, interaction: discord.Interaction) -> None:
        """Force a catalog refresh, clear cached storefronts, and report counts."""
        if not await self._owner_only(interaction):
            return
        await interaction.response.defer(thinking=True, ephemeral=True)
        started = monotonic()
        try:
            await self.bot.catalog.refresh()
            cleared = await self.bot.shop.clear_all_cached_storefronts()
        except Exception:
            log.exception("Could not refresh the catalog or clear the shop caches")
            await error(interaction, "error-command-failed")
            return
        log.info(
            "Refreshed catalog with %d skins and %d bundles; cleared %d shop caches by %s in %s",
            len(self.bot.catalog.skins),
            len(self.bot.catalog.bundles),
            cleared,
            user_label(interaction.user),
            location_label(interaction),
        )
        card = embed(
            translated(
                interaction,
                "dev-sync-complete",
                skins=len(self.bot.catalog.skins),
                bundles=len(self.bot.catalog.bundles),
                accounts=cleared,
                seconds=f"{monotonic() - started:.1f}",
            )
        )
        await interaction.followup.send(embed=card, ephemeral=True)

    @dev.command(
        name="inspect",
        description="Show retained BotFragg data for a user or server",
        extras={"owner_only": True},
    )
    @app_commands.describe(
        type="Whether the ID belongs to a user or a server",
        id="Discord snowflake ID",
    )
    @app_commands.choices(
        type=[
            app_commands.Choice(name="user", value="user"),
            app_commands.Choice(name="server", value="server"),
        ]
    )
    async def inspect(
        self, interaction: discord.Interaction, type: str, id: str
    ) -> None:
        """Render the same diagnostics the old user and server commands showed."""
        if not await self._owner_only(interaction):
            return
        identifier = self._snowflake(id)
        if identifier is None:
            await error(interaction, "dev-inspect-id-invalid")
            return
        await interaction.response.defer(thinking=True, ephemeral=True)
        if type == "user":
            try:
                user = self.bot.get_user(identifier) or await self.bot.fetch_user(
                    identifier
                )
            except discord.HTTPException:
                user = None
            if user is None:
                await error(interaction, "dev-inspect-user-missing")
                return
            card = await self._user_card(user)
        else:
            server = self.bot.get_guild(identifier)
            if server is None:
                await error(interaction, "dev-inspect-server-missing")
                return
            card = await self._server_card(server)
        log.info(
            "Inspected %s %d by %s in %s",
            type,
            identifier,
            user_label(interaction.user),
            location_label(interaction),
        )
        await interaction.followup.send(embed=card, ephemeral=True)

    async def _notify_moderation_user(
        self, user_id: int, *, unbanned: bool = False, reason: str | None
    ) -> bool:
        """DM a moderated user the outcome and report whether it was delivered."""
        try:
            user = self.bot.get_user(user_id) or await self.bot.fetch_user(user_id)
        except DISCORD_HTTP_ERRORS:
            log.warning("Could not resolve a moderated user", exc_info=True)
            return False
        try:
            stored = await User.get_or_none(id=user_id)
        except Exception:
            log.warning("Could not read a moderated user's locale", exc_info=True)
            stored = None
        locale_value = stored.locale if stored else getattr(user, "locale", None)
        locale = discord.Locale.american_english
        if locale_value:
            with contextlib.suppress(ValueError):
                locale = discord.Locale(locale_value)
        card = (
            self.bot.dev_notices.unbanned_embed(locale)
            if unbanned
            else self.bot.dev_notices.banned_embed(locale)
        )
        if reason:
            card.add_field(
                name=self.bot.translator.text(locale, "dev-maintenance-reason"),
                value=reason,
                inline=False,
            )
        try:
            controls = self.bot.dev_notices.support_view(locale)
            if controls is None:
                await user.send(embed=card)
            else:
                await user.send(embed=card, view=controls)
        except DISCORD_HTTP_ERRORS:
            log.warning("Could not DM a moderated user", exc_info=True)
            return False
        return True

    @dev.command(
        name="ban",
        description="Block a user, server, or custom pattern from using BotFragg",
        extras={"owner_only": True},
    )
    @app_commands.describe(
        type="Whether the target is a user, server, or custom pattern",
        id="Discord snowflake ID, or a custom regex pattern",
        reason="Optional reason shown to a user target and kept in the ban history",
    )
    @app_commands.choices(
        type=[
            app_commands.Choice(name="user", value="user"),
            app_commands.Choice(name="server", value="server"),
            app_commands.Choice(name="custom", value="custom"),
        ]
    )
    async def ban(
        self,
        interaction: discord.Interaction,
        type: str,
        id: str,
        reason: app_commands.Range[str, 1, 500] | None = None,
    ) -> None:
        """Ban a user or server, or apply a custom regex ban rule."""
        if not await self._owner_only(interaction):
            return
        if type == "custom":
            await self._ban_custom_pattern(interaction, id, reason)
            return
        identifier = self._snowflake(id)
        if identifier is None:
            await error(interaction, "dev-inspect-id-invalid")
            return
        if type == "user" and self._is_owner_id(identifier):
            await error(interaction, "dev-ban-owner")
            return
        await interaction.response.defer(ephemeral=True, thinking=True)
        try:
            changed, count = await self.bot.moderation.ban(
                type, identifier, reason, interaction.user.id
            )
        except Exception:
            log.exception("Could not persist the moderation ban")
            await error(interaction, "dev-write-failed")
            return
        if not changed:
            await info(
                interaction,
                "dev-ban-already",
                type=type,
                id=str(identifier),
                count=count,
            )
            return
        log.info(
            "Banned %s %d (bans recorded=%d) by %s in %s reason=%r",
            type,
            identifier,
            count,
            user_label(interaction.user),
            location_label(interaction),
            reason,
        )
        notified = True
        if type == "user":
            notified = await self._notify_moderation_user(identifier, reason=reason)
        card = embed(
            translated(
                interaction,
                "dev-ban-success",
                type=type,
                id=str(identifier),
                count=count,
            )
        )
        if reason:
            card.add_field(
                name=translated(interaction, "dev-maintenance-reason"),
                value=reason,
                inline=False,
            )
        if not notified:
            card.add_field(
                name=translated(interaction, "dev-dm-status"),
                value=translated(interaction, "dev-dm-failed"),
                inline=False,
            )
        await interaction.followup.send(embed=card, ephemeral=True)

    @dev.command(
        name="unban",
        description="Restore BotFragg access for a user, server, or custom pattern",
        extras={"owner_only": True},
    )
    @app_commands.describe(
        type="Whether the target is a user, server, or custom pattern",
        id="Discord snowflake ID, or a custom regex pattern",
        reason="Optional reason shown to a user target and kept in the unban history",
    )
    @app_commands.choices(
        type=[
            app_commands.Choice(name="user", value="user"),
            app_commands.Choice(name="server", value="server"),
            app_commands.Choice(name="custom", value="custom"),
        ]
    )
    async def unban(
        self,
        interaction: discord.Interaction,
        type: str,
        id: str,
        reason: app_commands.Range[str, 1, 500] | None = None,
    ) -> None:
        """Unban a user or server, or remove a custom regex ban rule."""
        if not await self._owner_only(interaction):
            return
        if type == "custom":
            await self._unban_custom_pattern(interaction, id, reason)
            return
        identifier = self._snowflake(id)
        if identifier is None:
            await error(interaction, "dev-inspect-id-invalid")
            return
        await interaction.response.defer(ephemeral=True, thinking=True)
        try:
            changed, count = await self.bot.moderation.unban(
                type, identifier, reason, interaction.user.id
            )
        except Exception:
            log.exception("Could not persist the moderation unban")
            await error(interaction, "dev-write-failed")
            return
        if not changed:
            await info(
                interaction, "dev-unban-not-banned", type=type, id=str(identifier)
            )
            return
        log.info(
            "Unbanned %s %d by %s in %s reason=%r",
            type,
            identifier,
            user_label(interaction.user),
            location_label(interaction),
            reason,
        )
        notified = True
        if type == "user":
            notified = await self._notify_moderation_user(
                identifier, unbanned=True, reason=reason
            )
        card = embed(
            translated(
                interaction,
                "dev-unban-success",
                type=type,
                id=str(identifier),
                count=count,
            )
        )
        if reason:
            card.add_field(
                name=translated(interaction, "dev-maintenance-reason"),
                value=reason,
                inline=False,
            )
        if not notified:
            card.add_field(
                name=translated(interaction, "dev-dm-status"),
                value=translated(interaction, "dev-dm-failed"),
                inline=False,
            )
        await interaction.followup.send(embed=card, ephemeral=True)

    async def _ban_custom_pattern(
        self,
        interaction: discord.Interaction,
        pattern: str,
        reason: str | None,
    ) -> None:
        """Validate and persist a custom regex ban rule."""
        try:
            compile_custom_pattern(pattern)
        except ValueError:
            await error(interaction, "dev-ban-custom-invalid")
            return
        await interaction.response.defer(ephemeral=True, thinking=True)
        try:
            changed = await self.bot.moderation.ban_pattern(
                pattern, reason, interaction.user.id
            )
        except Exception:
            log.exception("Could not persist the moderation pattern ban")
            await error(interaction, "dev-write-failed")
            return
        if not changed:
            await info(interaction, "dev-ban-custom-already", pattern=pattern)
            return
        log.info(
            "Banned custom pattern %r by %s in %s reason=%r",
            pattern,
            user_label(interaction.user),
            location_label(interaction),
            reason,
        )
        card = embed(translated(interaction, "dev-ban-custom-success", pattern=pattern))
        if reason:
            card.add_field(
                name=translated(interaction, "dev-maintenance-reason"),
                value=reason,
                inline=False,
            )
        await interaction.followup.send(embed=card, ephemeral=True)

    async def _unban_custom_pattern(
        self,
        interaction: discord.Interaction,
        pattern: str,
        reason: str | None,
    ) -> None:
        """Validate and deactivate a custom regex ban rule."""
        try:
            compile_custom_pattern(pattern)
        except ValueError:
            await error(interaction, "dev-ban-custom-invalid")
            return
        await interaction.response.defer(ephemeral=True, thinking=True)
        try:
            changed = await self.bot.moderation.unban_pattern(
                pattern, reason, interaction.user.id
            )
        except Exception:
            log.exception("Could not persist the moderation pattern unban")
            await error(interaction, "dev-write-failed")
            return
        if not changed:
            await info(interaction, "dev-unban-custom-not-banned", pattern=pattern)
            return
        log.info(
            "Unbanned custom pattern %r by %s in %s reason=%r",
            pattern,
            user_label(interaction.user),
            location_label(interaction),
            reason,
        )
        card = embed(
            translated(interaction, "dev-unban-custom-success", pattern=pattern)
        )
        if reason:
            card.add_field(
                name=translated(interaction, "dev-maintenance-reason"),
                value=reason,
                inline=False,
            )
        await interaction.followup.send(embed=card, ephemeral=True)

    @staticmethod
    def _snowflake(value: str) -> int | None:
        """Parse a Discord snowflake, rejecting non-decimal or over-long values."""
        return int(value) if value.isdecimal() and len(value) <= 20 else None

    def _is_owner_id(self, user_id: int) -> bool:
        """Return whether an ID belongs to a configured or resolved bot owner."""
        return user_id == self.bot.owner_id or user_id in (self.bot.owner_ids or ())

    async def _moderation_lines(self, target_type: str, target_id: int) -> list[str]:
        """Summarize the ban state and latest ban for an inspect card."""
        banned = self.bot.moderation.is_banned(
            target_id if target_type == "user" else None,
            target_id if target_type == "server" else None,
        )
        count = await self.bot.moderation.ban_count(target_type, target_id)
        latest = await self.bot.moderation.latest_ban(target_type, target_id)
        lines = [
            f"**Banned:** {'Yes' if banned else 'No'}",
            f"**Bans recorded:** {count}",
        ]
        if latest is not None:
            lines.append(f"**Latest ban:** {timestamp(latest.created_at)}")
            if latest.reason:
                lines.append(f"**Latest ban reason:** {latest.reason}")
        return lines

    async def _user_card(self, user: discord.User) -> discord.Embed:
        """Build the retained user diagnostics shown by inspect."""
        command_count, favorite = await command_stats(user_id=user.id)
        shared_guilds = 0
        owned_guilds = 0
        for guild in self.bot.guilds:
            if guild.owner_id == user.id:
                shared_guilds += 1
                owned_guilds += 1
            elif guild.get_member(user.id):
                shared_guilds += 1
        card = embed(title=f"User information: {user}", colour=0x9C84EF)
        card.description = "\n".join(
            [
                f"**Full username:** [{user}](https://discord.com/users/{user.id})",
                f"**ID:** {user.id}",
                f"**Avatar URL:** [Click here]({user.display_avatar.url})",
                f"**Shared servers (cached; may be incomplete):** {shared_guilds}",
                f"**Owned servers:** {owned_guilds}",
                f"**Commands used (retained):** {command_count}",
                f"**Most used command:** {favorite or 'None'}",
                *await self._moderation_lines("user", user.id),
            ]
        )
        card.set_thumbnail(url=user.display_avatar.url)
        return card

    async def _server_card(self, server: discord.Guild) -> discord.Embed:
        """Build the retained server diagnostics shown by inspect."""
        command_count, favorite = await command_stats(guild_id=server.id)
        members = server.member_count
        member_count = members if members is not None else "Unknown"
        card = embed(title="Server information", colour=discord.Color.blurple().value)
        card.add_field(
            name="Key details",
            value="\n".join(
                (
                    f"**Server name:** {server.name}",
                    f"**Server ID:** {server.id}",
                    f"**Members (cached; may be outdated):** {member_count}",
                    f"**Owner:** <@{server.owner_id}> ({server.owner_id})",
                )
            ),
            inline=False,
        )
        card.add_field(
            name="Additional details",
            value="\n".join(
                [
                    f"**Created:** {timestamp(server.created_at)}",
                    f"**Commands used (retained):** {command_count}",
                    f"**Most used command:** {favorite or 'None'}",
                    f"**Channels / roles:** {len(server.channels)} / {len(server.roles)}",
                    *await self._moderation_lines("server", server.id),
                ]
            ),
            inline=False,
        )
        if server.icon:
            card.set_thumbnail(url=server.icon.url)
        return card

    async def announcement_read(
        self, interaction: discord.Interaction, payload: str
    ) -> None:
        """Record one read announcement and replace its message without the button."""
        try:
            await self.bot.dev_notices.mark_read(interaction.user.id, int(payload))
        except Exception:
            log.exception("Could not record the dev announcement as read")
            await error(interaction, "dev-write-failed")
            return
        await interaction.response.edit_message(
            embed=embed(
                translated(interaction, "dev-announcement-read"),
                title=translated(interaction, "dev-announcement-title"),
            ),
            view=None,
        )


async def setup(bot: BotFraggBot) -> None:
    """Register the owner-only operational controls with the bot."""
    await bot.add_cog(DevCog(bot))
