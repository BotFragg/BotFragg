"""General BotFragg commands for status, links, help, and shard health."""

from __future__ import annotations

import asyncio
import logging
import platform
import re
from datetime import UTC, datetime
from time import monotonic

import discord
import psutil
from discord import app_commands
from discord.ext import commands, tasks

from ..bot import BotFraggBot
from ..config import ROOT
from ..database import (
    TRANSIENT_DATABASE_ERRORS,
    get_shard_status_message_id,
    ping_database,
    save_shard_status_message,
)
from ..health import JobHealth
from ..localization import BotFraggTranslator
from ..services.accounts import count_registered_users
from ..services.http import HTTPFailureError
from ..views import timestamp
from ..views.ui import embed, error, link_buttons, translated, view


log = logging.getLogger(__name__)

GITHUB_COMMITS_URL = "https://api.github.com/repos/BotFragg/BotFragg/commits?per_page=5"
GITHUB_REPOSITORY_URL = "https://github.com/BotFragg/BotFragg"
GITHUB_COMMIT_URL = f"{GITHUB_REPOSITORY_URL}/commit/{{}}"
PUBLIC_INVITE_URL = "https://discord.com/oauth2/authorize?client_id=808657534025072651"
PUBLIC_WEBSITE_URL = "https://botfragg.imkks.fyi/"
KO_FI_URL = "https://ko-fi.com/kumkashree"
DONATION_URLS = (
    ("donate-kofi-button", KO_FI_URL),
    ("donate-github-button", "https://github.com/sponsors/BotFragg"),
)
GITHUB_CACHE_SECONDS = 1800
# A failed fetch is retried soon instead of being cached for the full window.
GITHUB_RETRY_SECONDS = 60
# Same bound as the health probe, so a stalled database cannot hang /ping.
PING_TIMEOUT_SECONDS = 5
COMMIT_SHA = re.compile(r"[0-9a-f]{40,64}", re.IGNORECASE)


class ExtraCog(commands.Cog):
    """Provide public utility commands and the persistent shard-status message."""

    def __init__(self, bot: BotFraggBot) -> None:
        """Store the bot and record when this cog started for the info command."""
        self.bot = bot
        self.shard_status.add_exception_type(*TRANSIENT_DATABASE_ERRORS)
        self.job_health = JobHealth(330)
        self.started_at = datetime.now(UTC)
        self._latest_updates: list[tuple[str, str | None, str | None]] | None = None
        self._latest_updates_expires = 0.0
        self._latest_updates_lock = asyncio.Lock()
        self._mentions: dict[str, str] | None = None
        self.source_line_count: int | None
        # shortcut: pending IDs survive only this cog; durable recovery needs an outbox.
        self._pending_status_message: int | None = None
        try:
            self.source_line_count = sum(
                len(path.read_text(encoding="utf-8").splitlines())
                for path in (ROOT / "src").rglob("*.py")
            )
        except OSError:
            self.source_line_count = None

    async def cog_load(self) -> None:
        """Start shard-status updates when their destination is configured."""
        if self.bot.config.shard_status_channel_id:
            self.shard_status.start()

    async def cog_unload(self) -> None:
        """Cancel and await the shard-status task during extension shutdown."""
        task = self.shard_status.get_task()
        self.shard_status.cancel()
        if task is not None and task is not asyncio.current_task():
            await asyncio.gather(task, return_exceptions=True)

    @app_commands.command(
        name=app_commands.locale_str("ping", key="command-ping-name"),
        description=app_commands.locale_str(
            "Show BotFragg's current latency", key="command-ping-description"
        ),
    )
    @app_commands.guild_only()
    async def ping(self, interaction: discord.Interaction) -> None:
        """Report Discord gateway latency and a live database probe duration."""
        await interaction.response.defer(thinking=True)
        started = monotonic()
        try:
            await asyncio.wait_for(ping_database(), timeout=PING_TIMEOUT_SECONDS)
            database_ms: float | None = (monotonic() - started) * 1000
        except TRANSIENT_DATABASE_ERRORS:
            database_ms = None
        shard = (
            self.bot.get_shard(interaction.guild.shard_id)
            if interaction.guild
            else None
        )
        websocket_ms = (shard.latency if shard else self.bot.latency) * 1000
        card = embed(title=translated(interaction, "ping-title"))
        card.add_field(
            name=translated(interaction, "ping-websocket-latency"),
            value=f"{websocket_ms:.0f}ms",
        )
        card.add_field(
            name=translated(interaction, "ping-database-latency"),
            value=(
                translated(interaction, "common-unavailable")
                if database_ms is None
                else f"{database_ms:.0f}ms"
            ),
        )
        await interaction.followup.send(embed=card)

    @app_commands.command(
        name=app_commands.locale_str("botinfo", key="command-botinfo-name"),
        description=app_commands.locale_str(
            "Show information about BotFragg", key="command-botinfo-description"
        ),
    )
    @app_commands.guild_only()
    async def botinfo(self, interaction: discord.Interaction) -> None:
        """Show recent public updates and BotFragg runtime information."""
        await interaction.response.defer(thinking=True)
        user = self.bot.user
        if not user:
            await error(interaction, "error-bot-starting")
            return
        registered_users = await count_registered_users()
        members = sum(guild.member_count or 0 for guild in self.bot.guilds)
        channels = sum(len(guild.channels) for guild in self.bot.guilds)
        try:
            process = psutil.Process()
            cpu_percent = await asyncio.to_thread(process.cpu_percent, 0.1)
            memory_mb = process.memory_info().rss / (1024 * 1024)
            system_started = psutil.boot_time()
        except psutil.Error:
            cpu_percent = memory_mb = system_started = None
        source_lines = (
            self.source_line_count
            if self.source_line_count is not None
            else translated(interaction, "common-unavailable")
        )
        system_uptime = (
            timestamp(system_started)
            if system_started is not None
            else translated(interaction, "common-unavailable")
        )
        cpu_usage = (
            round(cpu_percent, 1)
            if cpu_percent is not None
            else translated(interaction, "common-unavailable")
        )
        cpu_unit = "%" if cpu_percent is not None else ""
        memory_usage = (
            round(memory_mb, 2)
            if memory_mb is not None
            else translated(interaction, "common-unavailable")
        )
        memory_unit = " MB" if memory_mb is not None else ""
        card = embed(
            translated(interaction, "botinfo-description"),
            title=translated(interaction, "botinfo-title", name=user.name),
        )
        card.add_field(
            name=translated(interaction, "botinfo-recent-commits"),
            value=await self._latest_commit_summary(interaction.locale),
            inline=False,
        )
        card.add_field(
            name=translated(interaction, "botinfo-community"),
            value=(
                translated(interaction, "botinfo-servers", count=len(self.bot.guilds))
                + "\n"
                + translated(
                    interaction, "botinfo-registered-users", count=registered_users
                )
                + "\n"
                + translated(interaction, "botinfo-members", count=members)
                + "\n"
                + translated(interaction, "botinfo-channels", count=channels)
                + "\n"
                + translated(
                    interaction,
                    "botinfo-commands",
                    count=len(self.bot.tree.get_commands()),
                )
            ),
            inline=True,
        )
        card.add_field(
            name=translated(interaction, "botinfo-software"),
            value=(
                translated(interaction, "botinfo-source-lines", count=source_lines)
                + "\n"
                + translated(
                    interaction, "botinfo-python", version=platform.python_version()
                )
                + "\n"
                + translated(
                    interaction, "botinfo-discord-py", version=discord.__version__
                )
            ),
            inline=True,
        )
        card.add_field(
            name=translated(interaction, "botinfo-process"),
            value=(
                translated(interaction, "botinfo-os", name=platform.system())
                + "\n"
                + translated(
                    interaction,
                    "botinfo-bot-uptime",
                    timestamp=timestamp(self.started_at),
                )
                + "\n"
                + translated(
                    interaction, "botinfo-system-uptime", timestamp=system_uptime
                )
                + "\n"
                + translated(
                    interaction, "botinfo-process-cpu", value=cpu_usage, unit=cpu_unit
                )
                + "\n"
                + translated(
                    interaction,
                    "botinfo-memory",
                    value=memory_usage,
                    unit=memory_unit,
                )
            ),
            inline=False,
        )
        card.set_thumbnail(url=user.display_avatar.url)
        await interaction.followup.send(
            embed=card, allowed_mentions=discord.AllowedMentions.none()
        )

    async def _latest_commit_summary(self, locale: discord.Locale) -> str:
        """Fetch and cache five public commits, formatting them per request locale."""
        if monotonic() >= self._latest_updates_expires:
            async with self._latest_updates_lock:
                if monotonic() >= self._latest_updates_expires:
                    self._latest_updates = None
                    try:
                        response = await self.bot.riot_http.request(
                            "GET",
                            GITHUB_COMMITS_URL,
                            headers={
                                "Accept": "application/vnd.github+json",
                                "User-Agent": "BotFragg",
                                "X-GitHub-Api-Version": "2022-11-28",
                            },
                        )
                    except HTTPFailureError:
                        response = None
                        log.warning(
                            "Could not fetch the recent GitHub commits", exc_info=True
                        )
                    if (
                        response
                        and response.status == 200
                        and isinstance(response.data, list)
                    ):
                        updates = []
                        for commit in response.data[:5]:
                            if not isinstance(commit, dict):
                                continue
                            sha = commit.get("sha")
                            details = commit.get("commit")
                            if (
                                not isinstance(sha, str)
                                or not COMMIT_SHA.fullmatch(sha)
                                or not isinstance(details, dict)
                            ):
                                continue
                            message = details.get("message")
                            subject = (
                                discord.utils.escape_markdown(
                                    message.splitlines()[0].strip()
                                )
                                if isinstance(message, str) and message.strip()
                                else None
                            )
                            if subject and len(subject) > 100:
                                subject = subject[:97] + "..."
                            author = details.get("author") or details.get("committer")
                            commit_date = (
                                author.get("date") if isinstance(author, dict) else None
                            )
                            updates.append((sha, subject, commit_date))
                        if updates or not response.data:
                            self._latest_updates = updates
                    self._latest_updates_expires = monotonic() + (
                        GITHUB_CACHE_SECONDS
                        if self._latest_updates is not None
                        else GITHUB_RETRY_SECONDS
                    )

        if self._latest_updates is None:
            return self.bot.translator.text(locale, "botinfo-commits-unavailable")
        if not self._latest_updates:
            return self.bot.translator.text(locale, "botinfo-no-commits")

        lines = []
        for sha, subject, commit_date in self._latest_updates:
            age = ""
            if isinstance(commit_date, str):
                try:
                    committed = datetime.fromisoformat(commit_date)
                    age = " · " + self.bot.translator.text(
                        locale, "botinfo-commit-date", timestamp=timestamp(committed)
                    )
                except ValueError:
                    pass
            lines.append(
                f"[`{sha[:7]}`]({GITHUB_COMMIT_URL.format(sha)}) "
                f"{subject or self.bot.translator.text(locale, 'botinfo-commit')}{age}"
            )
        return "\n".join(lines)[:1024]

    def _public_links(self, locale: discord.Locale) -> discord.ui.View:
        """Build public links, defaulting the website to the project site."""
        links = [("link-invite", PUBLIC_INVITE_URL)]
        links.extend(
            (label, url)
            for label, url in (
                ("link-support", self.bot.config.support_url),
                ("link-vote", self.bot.config.vote_url),
                ("link-website", self.bot.config.website_url or PUBLIC_WEBSITE_URL),
                ("link-github", GITHUB_REPOSITORY_URL),
            )
            if url
        )
        return link_buttons(self.bot.translator, locale, links)

    @staticmethod
    def _help_category(
        command: app_commands.Command,
        translator: BotFraggTranslator,
        locale: discord.Locale,
    ) -> str:
        """Use each command's cog module to place it in a help category."""
        module = command.module or ""
        component = module.partition("src.cogs.")[2].split(".", 1)[0]
        category = {
            "extra": "help-category-misc",
            "valorant": "help-category-valorant",
        }.get(component, component.replace("_", " ").title() or "Other")
        category_name = (
            translator.text(locale, category)
            if category.startswith("help-category-")
            else category
        )
        return translator.text(locale, "help-category-commands", category=category_name)

    @staticmethod
    def _command_mentions(commands: list[app_commands.AppCommand]) -> dict[str, str]:
        """Return Discord-formatted mentions for all synced commands and subcommands."""
        mentions: dict[str, str] = {}
        pending: list[app_commands.AppCommandGroup] = []
        for command in commands:
            mentions[command.name] = command.mention
            pending.extend(
                option
                for option in command.options
                if isinstance(option, app_commands.AppCommandGroup)
            )
        while pending:
            group = pending.pop()
            mentions[group.qualified_name] = group.mention
            pending.extend(
                option
                for option in group.options
                if isinstance(option, app_commands.AppCommandGroup)
            )
        return mentions

    @app_commands.command(
        name=app_commands.locale_str("help", key="command-help-name"),
        description=app_commands.locale_str(
            "Show BotFragg's slash commands", key="command-help-description"
        ),
    )
    async def help(self, interaction: discord.Interaction) -> None:
        """List registered slash commands by category in the embed description."""
        await interaction.response.defer(thinking=True)
        user = self.bot.user
        if not user:
            await error(interaction, "error-bot-starting")
            return

        mentions = self._mentions
        if mentions is None:
            try:
                mentions = self._command_mentions(await self.bot.tree.fetch_commands())
            except discord.HTTPException:
                log.warning(
                    "Could not fetch command mentions for the help command",
                    exc_info=True,
                )
                mentions = {}
            else:
                # Command lists change only on sync, which happens at startup.
                self._mentions = mentions

        categories: dict[str, list[str]] = {}
        for command in self.bot.tree.walk_commands():
            if not isinstance(command, app_commands.Command):
                continue
            if command.extras.get("owner_only"):
                continue
            mention = mentions.get(command.qualified_name)
            command_name = mention or f"`/{command.qualified_name}`"
            description_key = (
                "command-" + command.qualified_name.replace(" ", "-") + "-description"
            )
            description = self.bot.translator.text(interaction.locale, description_key)
            if description == description_key:
                description = command.description
            description = discord.utils.escape_markdown(description)
            category = self._help_category(
                command, self.bot.translator, interaction.locale
            )
            categories.setdefault(category, []).append(
                self.bot.translator.text(
                    interaction.locale,
                    "help-command-entry",
                    command=command_name,
                    description=description,
                )
            )

        lines = [translated(interaction, "help-intro")]
        for category, entries in categories.items():
            lines.extend(("", f"**{category}**", *entries))

        controls = self._public_links(interaction.locale)
        card = embed(
            "\n".join(lines),
            title=translated(interaction, "help-title"),
        )
        card.set_thumbnail(url=user.display_avatar.url)
        await interaction.followup.send(
            embed=card,
            view=controls,
            allowed_mentions=discord.AllowedMentions.none(),
        )

    @app_commands.command(
        name=app_commands.locale_str("links", key="command-links-name"),
        description=app_commands.locale_str(
            "Show BotFragg's public links", key="command-links-description"
        ),
    )
    async def links(self, interaction: discord.Interaction) -> None:
        """Show the invite, project website, and any configured support or vote link."""
        await interaction.response.defer(thinking=True)
        user = self.bot.user
        if not user:
            await error(interaction, "error-bot-starting")
            return
        controls = self._public_links(interaction.locale)
        card = embed(
            translated(interaction, "links-description"),
            title=translated(interaction, "links-title"),
        )
        card.set_thumbnail(url=user.display_avatar.url)
        await interaction.followup.send(embed=card, view=controls)

    @app_commands.command(
        name=app_commands.locale_str("vote", key="command-vote-name"),
        description=app_commands.locale_str(
            "Vote for BotFragg on top.gg", key="command-vote-description"
        ),
    )
    async def vote(self, interaction: discord.Interaction) -> None:
        """Show the configured top.gg vote link."""
        await interaction.response.defer(thinking=True, ephemeral=True)
        vote_url = self.bot.config.vote_url
        if not vote_url:
            await error(interaction, "vote-not-configured")
            return
        card = embed(
            translated(interaction, "vote-description"),
            title=translated(interaction, "link-vote"),
        )
        await interaction.followup.send(
            embed=card,
            view=link_buttons(
                self.bot.translator,
                interaction.locale,
                [("link-vote", vote_url)],
            ),
            ephemeral=True,
        )

    @app_commands.command(
        name=app_commands.locale_str("donate", key="command-donate-name"),
        description=app_commands.locale_str(
            "Support BotFragg's development", key="command-donate-description"
        ),
    )
    async def donate(self, interaction: discord.Interaction) -> None:
        """Show the project's Ko-fi and GitHub Sponsors links as buttons."""
        await interaction.response.defer(thinking=True)
        user = self.bot.user
        if user is None:
            await error(interaction, "error-bot-starting")
            return
        card = embed(
            translated(interaction, "donate-description"),
            title=translated(interaction, "donate-title"),
        )
        card.set_thumbnail(url=user.display_avatar.url)
        controls = view(
            *(
                discord.ui.Button(
                    label=self.bot.translator.text(interaction.locale, key),
                    url=url,
                )
                for key, url in DONATION_URLS
            )
        )
        await interaction.followup.send(embed=card, view=controls)

    @tasks.loop(seconds=30)
    async def shard_status(self) -> None:
        """Measure the shard-status job and preserve its existing retry behavior."""
        with self.job_health.track("shard_status"):
            await self._update_shard_status()

    async def _update_shard_status(self) -> None:
        """Update or recreate the persistent embed containing per-shard health."""
        channel_id = self.bot.config.shard_status_channel_id
        if not channel_id:
            return

        async def edit_saved_status(
            channel: discord.abc.Messageable, message_id: int, card: discord.Embed
        ) -> bool:
            try:
                message = await channel.fetch_message(message_id)
                await message.edit(embed=card)
            except discord.NotFound:
                return False
            else:
                return True

        async def update_status() -> None:
            channel = self.bot.get_channel(channel_id) or await self.bot.fetch_channel(
                channel_id
            )
            if not isinstance(channel, discord.abc.Messageable):
                self.job_health.failure("shard_status")
                return
            card = embed(title="Shard information")
            shard_ids = sorted(self.bot.shards)
            for shard_id in shard_ids[:25]:
                shard = self.bot.get_shard(shard_id)
                latency = "N/A" if not shard else f"{shard.latency * 1000:.0f}ms"
                guilds = sum(guild.shard_id == shard_id for guild in self.bot.guilds)
                card.add_field(
                    name=f"Shard {shard_id}",
                    value=f"**Latency:** {latency}\n**Servers:** {guilds}",
                )
            if len(shard_ids) > 25:
                card.set_footer(text=f"Shards {shard_ids[25]}-{shard_ids[-1]} omitted")
            card.timestamp = datetime.now(UTC)
            saved_message_id = self._pending_status_message
            if saved_message_id is not None:
                await save_shard_status_message(channel_id, saved_message_id)
                self._pending_status_message = None
            else:
                saved_message_id = await get_shard_status_message_id(channel_id)
            if saved_message_id and await edit_saved_status(
                channel, saved_message_id, card
            ):
                return
            message = await channel.send(embed=card)
            self._pending_status_message = message.id
            await save_shard_status_message(channel_id, message.id)
            self._pending_status_message = None

        try:
            await update_status()
        except discord.HTTPException:
            self.job_health.failure("shard_status")
            log.warning("Could not update the shard status message", exc_info=True)

    @shard_status.before_loop
    async def before_shard_status(self) -> None:
        """Wait for Discord readiness before the first shard-status update."""
        await self.bot.wait_until_ready()


async def setup(bot: BotFraggBot) -> None:
    """Register the general utility cog with the bot."""
    await bot.add_cog(ExtraCog(bot))
