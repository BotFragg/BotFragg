"""Discord client construction, command handling, service wiring, and shutdown."""

from __future__ import annotations

import logging
from collections.abc import Awaitable, Callable, Mapping, Sequence
from contextlib import AsyncExitStack

import discord
from discord import app_commands
from discord.ext import commands

from .config import Settings
from .database import close_database, connect_database
from .localization import BotFraggTranslator
from .monitoring import location_label, user_label
from .services.accounts import record_user_locale
from .services.analytics import command_analytics, record_command_invocation
from .services.auth import AuthService
from .services.catalog import CatalogService
from .services.crosshair import CrosshairService
from .services.crypto import AuthVault
from .services.dev_notices import DevNotices
from .services.emojis import ApplicationEmojiService
from .services.gameplay import GameplayService
from .services.http import HTTPClient
from .services.matches import MatchesService
from .services.moderation import ModerationService
from .services.profile import ProfileService
from .services.quotas import CommandQuota
from .services.shop import ShopService
from .services.shop_stats import ShopStatsService
from .services.valorant_status import StatusService
from .views import OwnedActionButton, OwnedSelect
from .views.ui import quota_error


log = logging.getLogger(__name__)
ComponentHandler = Callable[[discord.Interaction, str], Awaitable[None]]
EXTENSIONS = (
    "src.cogs.valorant.login",
    "src.cogs.valorant.logout",
    "src.cogs.valorant.accounts",
    "src.cogs.valorant.settings",
    "src.cogs.valorant.shop",
    "src.cogs.valorant.crosshair",
    "src.cogs.valorant.alerts",
    "src.cogs.valorant.battlepass",
    "src.cogs.valorant.penalties",
    "src.cogs.valorant.status",
    "src.cogs.valorant.profile",
    "src.cogs.valorant.loadout",
    "src.cogs.events",
    "src.cogs.extra",
    "src.cogs.dev",
    "src.cogs.tasks",
)


def _command_error_embed(
    translator: BotFraggTranslator, locale: discord.Locale | str | None = "en-US"
) -> discord.Embed:
    """Build the generic, user-safe response shown after an unhandled command error."""
    return discord.Embed(
        description=translator.text(locale, "error-unexpected-failure"),
        colour=0xFD4553,
    )


class BotFraggCommandTree(app_commands.CommandTree["BotFraggBot"]):
    """Application-command tree with shared context rules and error reporting."""

    def __init__(self, client: BotFraggBot) -> None:
        """Allow commands in servers and private contexts for guild and user installs."""
        super().__init__(
            client,
            allowed_contexts=app_commands.AppCommandContext(
                guild=True, dm_channel=True, private_channel=True
            ),
            allowed_installs=app_commands.AppInstallationType(guild=True, user=True),
        )

    async def interaction_check(
        self, interaction: discord.Interaction[BotFraggBot], /
    ) -> bool:
        """Allow the interaction unless maintenance or a quota blocks it."""
        if interaction.type is discord.InteractionType.autocomplete:
            return True
        data = interaction.data
        if isinstance(data, dict) and data.get("name") == "deletedata":
            return True
        if not await self.client.dev_notices.allow(interaction):
            return False
        # Peek only: /login later records a completed login, so opening the URL
        # repeatedly does not spend the quota.
        if isinstance(data, dict) and data.get("name") == "login":
            retry = self.client.quotas.retry_after(interaction.user.id, "login")
            if retry is not None:
                await quota_error(interaction, retry)
                return False
        retry = self.client.quotas.check(interaction.user.id, "command")
        if retry is not None:
            await quota_error(interaction, retry)
            return False
        return True

    async def _call(self, interaction: discord.Interaction[BotFraggBot]) -> None:
        """Record command executions and deliver pending dev notices afterwards."""
        if interaction.type is discord.InteractionType.autocomplete:
            await super()._call(interaction)
            return
        async with command_analytics(interaction.user.id) as cancelled:
            await super()._call(interaction)
            command = interaction.command
            if command is None or interaction.command_failed:
                return
            if command.qualified_name == "deletedata":
                return
            try:
                await record_command_invocation(
                    command=command.qualified_name,
                    user_id=interaction.user.id,
                    guild_id=interaction.guild_id,
                    channel_id=interaction.channel_id,
                    cancelled=cancelled,
                )
            except Exception:
                log.exception("Could not record command analytics")
            try:
                await record_user_locale(interaction.user.id, interaction.locale.value)
            except Exception:
                log.exception("Could not record the user locale")
            await self.client.dev_notices.deliver(interaction)

    @staticmethod
    def _command_name(data: Mapping[str, object]) -> str:
        """Return the dotted parent and subcommand path from Discord's payload."""
        parts = [str(data.get("name") or "unknown")]
        options = data.get("options")
        while isinstance(options, list):
            child = next(
                (
                    option
                    for option in options
                    if isinstance(option, dict) and option.get("type") in {1, 2}
                ),
                None,
            )
            if child is None:
                break
            parts.append(str(child.get("name") or "unknown"))
            options = child.get("options")
        return ".".join(parts)

    async def on_error(
        self,
        interaction: discord.Interaction[BotFraggBot],
        error: app_commands.AppCommandError,
        /,
    ) -> None:
        """Log unhandled app-command errors and send a private generic response."""
        command = interaction.command
        if command is not None and command._has_any_error_handlers():
            return
        command_name = (
            command.qualified_name
            if command is not None
            else self._command_name(interaction.data or {})
        )
        log.error(
            "/%s failed for %s in %s",
            command_name,
            user_label(interaction.user),
            location_label(interaction),
            exc_info=error,
        )
        try:
            card = _command_error_embed(self.client.translator, interaction.locale)
            if interaction.response.is_done():
                await interaction.followup.send(embed=card, ephemeral=True)
            else:
                await interaction.response.send_message(embed=card, ephemeral=True)
        except discord.HTTPException:
            log.warning("Could not deliver application-command error response")


class BotFraggBot(commands.AutoShardedBot):
    """Own Discord lifecycle and the shared Riot, database, and presentation services."""

    def __init__(self, config: Settings) -> None:
        """Configure the bot's intents and application services."""
        intents = discord.Intents.none()
        intents.guilds = True
        super().__init__(
            # Prefix commands are not supported: the bot does not request the
            # Message Content intent, so message text is never available.
            command_prefix=[],
            intents=intents,
            shard_count=config.shard_count,
            allowed_mentions=discord.AllowedMentions(
                users=True, roles=False, everyone=False, replied_user=False
            ),
            tree_cls=BotFraggCommandTree,
        )
        self.config = config
        self.translator = BotFraggTranslator()
        self.moderation = ModerationService()
        self.dev_notices = DevNotices(self)
        self.component_handlers: dict[str, ComponentHandler] = {}
        self.riot_http = HTTPClient(config)
        self.emoji_service = ApplicationEmojiService(self)
        self.vault = AuthVault(config.token_encryption_key)
        self.quotas = CommandQuota()
        self.auth = AuthService(
            config, self.riot_http, self.vault, moderation=self.moderation
        )
        self.catalog = CatalogService(self.riot_http)
        self.shop_stats = ShopStatsService(config.token_encryption_key)
        self.shop = ShopService(
            config,
            self.riot_http,
            self.auth,
            self.catalog,
            quotas=self.quotas,
            stats=self.shop_stats,
        )
        self.gameplay = GameplayService(self.riot_http, self.auth, self.catalog)
        self.crosshair = CrosshairService(self.auth, self.riot_http)
        self.valorant_status = StatusService(self.riot_http)
        self.profiles = ProfileService(self.riot_http, self.auth, self.catalog)
        self.matches = MatchesService(self.riot_http, self.auth)

    def register_component(self, action: str, handler: ComponentHandler) -> None:
        """Register a persistent component action, rejecting duplicate action names."""
        if action in self.component_handlers:
            raise RuntimeError(f"Component action already registered: {action}")
        self.component_handlers[action] = handler

    def _remove_component_handlers(self, cog: commands.Cog) -> None:
        """Discard only the handlers bound to the given cog instance."""
        self.component_handlers = {
            action: handler
            for action, handler in self.component_handlers.items()
            if getattr(handler, "__self__", None) is not cog
        }

    async def add_cog(
        self,
        cog: commands.Cog,
        /,
        *,
        override: bool = False,
        guild: discord.abc.Snowflake | None = discord.utils.MISSING,
        guilds: Sequence[discord.abc.Snowflake] = discord.utils.MISSING,
    ) -> None:
        """Discard a failed cog's component handlers so loading it can be retried."""
        try:
            await super().add_cog(cog, override=override, guild=guild, guilds=guilds)
        except BaseException:
            if (
                isinstance(cog, commands.Cog)
                and self.get_cog(cog.qualified_name) is not cog
            ):
                self._remove_component_handlers(cog)
            raise

    async def remove_cog(
        self,
        name: str,
        /,
        *,
        guild: discord.abc.Snowflake | None = discord.utils.MISSING,
        guilds: Sequence[discord.abc.Snowflake] = discord.utils.MISSING,
    ) -> commands.Cog | None:
        """Remove a cog's component handlers along with its commands and listeners."""
        cog = await super().remove_cog(name, guild=guild, guilds=guilds)
        if cog is not None:
            self._remove_component_handlers(cog)
        return cog

    async def setup_hook(self) -> None:
        """Initialize shared resources, load extensions, and optionally sync commands."""
        await connect_database(
            self.config, generate_schemas=self.config.app_env != "production"
        )
        await self.dev_notices.load()
        await self.moderation.load()
        await self.riot_http.start()
        try:
            await self.auth.refresh_version()
        except Exception:
            log.exception("Could not fetch the current Riot client version")
        try:
            await self.catalog.load()
        except Exception:
            log.exception("Could not initialize the VALORANT catalog")
        try:
            if self.catalog.update_prices(await self.shop_stats.load_prices()):
                await self.catalog.save_snapshot()
        except Exception:
            log.exception("Could not load stored skin prices")
        await self.emoji_service.warm()
        self.add_dynamic_items(OwnedActionButton, OwnedSelect)
        for extension in EXTENSIONS:
            await self.load_extension(extension)
        await self.tree.set_translator(self.translator)
        if self.config.auto_sync_commands:
            synced = await self.tree.sync()
            if isinstance(synced, list):
                log.info("Synced %d application commands", len(synced))

    async def on_ready(self) -> None:
        """Set the online activity and log the connected shard and guild counts."""
        await self.change_presence(
            status=discord.Status.online,
            activity=discord.Activity(
                type=discord.ActivityType.playing, name="VALORANT"
            ),
        )
        shards = self.shard_count or 1
        guilds = len(self.guilds)
        log.info(
            "Logged in as %s with %d shard%s and %d guild%s",
            user_label(self.user),
            shards,
            "s" if shards != 1 else "",
            guilds,
            "s" if guilds != 1 else "",
        )

    async def close(self) -> None:
        """Close Discord, Riot HTTP, and database resources in order."""
        log.info("Shutting down BotFragg")
        async with AsyncExitStack() as stack:
            stack.push_async_callback(close_database)
            stack.push_async_callback(self.riot_http.close)
            await super().close()
