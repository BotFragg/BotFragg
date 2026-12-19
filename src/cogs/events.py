"""Discord event listeners for analytics and guild notifications."""

from __future__ import annotations

import asyncio
import logging

import discord
from discord import app_commands
from discord.ext import commands

from ..bot import BotFraggBot
from ..monitoring import guild_label, location_label, user_label
from ..services.http import DISCORD_HTTP_ERRORS
from ..views import timestamp
from ..views.ui import embed, link_buttons
from .extra import GITHUB_REPOSITORY_URL, KO_FI_URL, PUBLIC_WEBSITE_URL


log = logging.getLogger(__name__)
guild_log = logging.getLogger(f"{__name__}.guild")


class EventsCog(commands.Cog):
    """Record successful commands and report configured Discord lifecycle events."""

    def __init__(self, bot: BotFraggBot) -> None:
        """Bind event handlers to the running bot instance."""
        self.bot = bot
        self._mentions: dict[str, str] | None = None
        self._mentions_lock = asyncio.Lock()

    @commands.Cog.listener()
    async def on_app_command_completion(
        self,
        interaction: discord.Interaction,
        command: app_commands.Command | app_commands.ContextMenu,
    ) -> None:
        """Log completed commands; the command tree coordinates analytics with deletion."""
        log.info(
            "/%s completed by %s in %s",
            command.qualified_name,
            user_label(interaction.user),
            location_label(interaction),
        )

    @commands.Cog.listener()
    async def on_guild_join(self, guild: discord.Guild) -> None:
        """Welcome the guild in its system channel and log the join."""
        log.info(
            "Joined guild %s with %s members",
            guild_label(guild),
            getattr(guild, "member_count", "unknown"),
        )
        await self._log_guild_event(
            guild, self.bot.config.guild_join_log_channel_id, "I've joined a guild!"
        )
        await self._welcome(guild)

    @commands.Cog.listener()
    async def on_guild_remove(self, guild: discord.Guild) -> None:
        """Send a summary to the channel configured for guild departures."""
        log.info("Left guild %s", guild_label(guild))
        await self._log_guild_event(
            guild, self.bot.config.guild_leave_log_channel_id, "I've left a guild!"
        )

    async def _log_guild_event(
        self, guild: discord.Guild, channel_id: int | None, title: str
    ) -> None:
        """Resolve a configured messageable channel and send a guild summary."""
        if not channel_id:
            return
        channel = self.bot.get_channel(channel_id)
        if channel is None:
            try:
                channel = await self.bot.fetch_channel(channel_id)
            except DISCORD_HTTP_ERRORS:
                guild_log.warning(
                    "Could not resolve guild event log channel", exc_info=True
                )
                return
        if not isinstance(channel, discord.abc.Messageable):
            guild_log.warning("Guild event log channel is not messageable")
            return
        owner = (
            f"<@{guild.owner_id}> ({guild.owner_id})" if guild.owner_id else "Unknown"
        )
        card = embed(
            "\n".join(
                (
                    f"**Guild:** {guild.name} ({guild.id})",
                    f"**Owner:** {owner}",
                    f"**Created:** {timestamp(guild.created_at)}",
                    f"**Members:** {guild.member_count or 0}",
                    f"**Channels:** {len(guild.text_channels)} text / {len(guild.voice_channels)} voice",
                )
            ),
            title=title,
            colour=0x36393F,
        )
        if guild.icon:
            card.set_thumbnail(url=guild.icon.url)
        card.set_footer(text=f"I'm in {len(self.bot.guilds)} guilds now")
        try:
            await channel.send(
                embed=card, allowed_mentions=discord.AllowedMentions.none()
            )
        except DISCORD_HTTP_ERRORS:
            guild_log.warning("Could not deliver guild event log", exc_info=True)

    async def _welcome(self, guild: discord.Guild) -> None:
        """Post the onboarding card to the guild's system channel when allowed."""
        channel = guild.system_channel
        member = guild.me
        if channel is None or member is None:
            return
        permissions = channel.permissions_for(member)
        if not (permissions.send_messages and permissions.embed_links):
            return
        locale = guild.preferred_locale
        translator = self.bot.translator
        mentions = await self._command_mentions()

        def command(name: str) -> str:
            """Return a clickable command mention, or its plain fallback."""
            return mentions.get(name) or f"/{name}"

        support_url = self.bot.config.support_url
        vote_url = self.bot.config.vote_url
        sections = [
            translator.text(locale, "join-intro"),
            translator.text(locale, "join-pitch"),
            translator.text(locale, "join-setup", login=command("login")),
            translator.text(
                locale,
                "join-commands",
                login=command("login"),
                account=command("account"),
                shop=command("shop"),
                alert=command("alert"),
            ),
            translator.text(locale, "join-help", help=command("help")),
        ]
        if support_url:
            sections.append(
                translator.text(locale, "join-feedback", support=support_url)
            )
        if vote_url:
            sections.append(translator.text(locale, "join-vote"))
        sections.extend(
            (
                translator.text(locale, "join-donate", donate=command("donate")),
                translator.text(locale, "join-star", github=GITHUB_REPOSITORY_URL),
                translator.text(locale, "join-thanks"),
            )
        )
        card = embed("\n\n".join(sections), title=translator.text(locale, "join-title"))
        links = []
        if support_url:
            links.append(("link-support", support_url))
        if vote_url:
            links.append(("link-vote", vote_url))
        links.extend(
            (
                ("link-website", self.bot.config.website_url or PUBLIC_WEBSITE_URL),
                ("donate-kofi-button", KO_FI_URL),
                ("join-github-button", GITHUB_REPOSITORY_URL),
            )
        )
        buttons = link_buttons(translator, locale, links)
        try:
            await channel.send(embed=card, view=buttons)
        except DISCORD_HTTP_ERRORS:
            guild_log.warning("Could not deliver the welcome card", exc_info=True)

    async def _command_mentions(self) -> dict[str, str]:
        """Fetch and cache clickable command mentions for the welcome card."""
        if self._mentions is not None:
            return self._mentions
        async with self._mentions_lock:
            if self._mentions is not None:
                return self._mentions
            try:
                commands = await self.bot.tree.fetch_commands()
            except DISCORD_HTTP_ERRORS:
                guild_log.warning(
                    "Could not fetch command mentions for the welcome card",
                    exc_info=True,
                )
                return {}
            self._mentions = {command.name: command.mention for command in commands}
            return self._mentions


async def setup(bot: BotFraggBot) -> None:
    """Register the Discord event-listener cog with the bot."""
    await bot.add_cog(EventsCog(bot))
