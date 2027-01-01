# BotFragg API reference

This reference covers application modules, classes, module-level functions, and class methods. It is generated from application source docstrings; edit those docstrings and regenerate this page when behavior or signatures change.

## `main.py`

Support the repository's ``python main.py`` startup command.

## `src/__init__.py`

BotFragg bot package.

## `src/bot.py`

Discord client construction, command handling, service wiring, and shutdown.

### `def _command_error_embed(translator: BotFraggTranslator, locale: discord.Locale | str | None = 'en-US') -> discord.Embed`

**Scope:** `src/bot.py` · `module`

[Source](../src/bot.py#L60)

Build the generic, user-safe response shown after an unhandled command error.

### `class BotFraggCommandTree(app_commands.CommandTree['BotFraggBot'])`

**Scope:** `src/bot.py` · `module`

[Source](../src/bot.py#L70)

Application-command tree with shared context rules and error reporting.

### `def __init__(self, client: BotFraggBot) -> None`

**Scope:** `src/bot.py` · `BotFraggCommandTree`

[Source](../src/bot.py#L73)

Allow commands in servers and private contexts for guild and user installs.

### `async def interaction_check(self, interaction: discord.Interaction[BotFraggBot], /) -> bool`

**Scope:** `src/bot.py` · `BotFraggCommandTree`

[Source](../src/bot.py#L83)

Allow the interaction unless maintenance or a quota blocks it.

### `async def _call(self, interaction: discord.Interaction[BotFraggBot]) -> None`

**Scope:** `src/bot.py` · `BotFraggCommandTree`

[Source](../src/bot.py#L107)

Record command executions and deliver pending dev notices afterwards.

### `def _command_name(data: Mapping[str, object]) -> str`

**Scope:** `src/bot.py` · `BotFraggCommandTree`

[Source](../src/bot.py#L136)

Return the dotted parent and subcommand path from Discord's payload.

### `async def on_error(self, interaction: discord.Interaction[BotFraggBot], error: app_commands.AppCommandError, /) -> None`

**Scope:** `src/bot.py` · `BotFraggCommandTree`

[Source](../src/bot.py#L155)

Log unhandled app-command errors and send a private generic response.

### `class BotFraggBot(commands.AutoShardedBot)`

**Scope:** `src/bot.py` · `module`

[Source](../src/bot.py#L187)

Own Discord lifecycle and the shared Riot, database, and presentation services.

### `def __init__(self, config: Settings) -> None`

**Scope:** `src/bot.py` · `BotFraggBot`

[Source](../src/bot.py#L190)

Configure the bot's intents and application services.

### `def register_component(self, action: str, handler: ComponentHandler) -> None`

**Scope:** `src/bot.py` · `BotFraggBot`

[Source](../src/bot.py#L233)

Register a persistent component action, rejecting duplicate action names.

### `def _remove_component_handlers(self, cog: commands.Cog) -> None`

**Scope:** `src/bot.py` · `BotFraggBot`

[Source](../src/bot.py#L239)

Discard only the handlers bound to the given cog instance.

### `async def add_cog(self, cog: commands.Cog, /, *, override: bool = False, guild: discord.abc.Snowflake | None = discord.utils.MISSING, guilds: Sequence[discord.abc.Snowflake] = discord.utils.MISSING) -> None`

**Scope:** `src/bot.py` · `BotFraggBot`

[Source](../src/bot.py#L247)

Discard a failed cog's component handlers so loading it can be retried.

### `async def remove_cog(self, name: str, /, *, guild: discord.abc.Snowflake | None = discord.utils.MISSING, guilds: Sequence[discord.abc.Snowflake] = discord.utils.MISSING) -> commands.Cog | None`

**Scope:** `src/bot.py` · `BotFraggBot`

[Source](../src/bot.py#L267)

Remove a cog's component handlers along with its commands and listeners.

### `async def setup_hook(self) -> None`

**Scope:** `src/bot.py` · `BotFraggBot`

[Source](../src/bot.py#L281)

Initialize shared resources, load extensions, and optionally sync commands.

### `async def on_ready(self) -> None`

**Scope:** `src/bot.py` · `BotFraggBot`

[Source](../src/bot.py#L312)

Set the online activity and log the connected shard and guild counts.

### `async def close(self) -> None`

**Scope:** `src/bot.py` · `BotFraggBot`

[Source](../src/bot.py#L331)

Close Discord, Riot HTTP, and database resources in order.

## `src/cogs/__init__.py`

Discord command cogs.

## `src/cogs/dev.py`

Owner-only operational commands for notices, cache refreshes, and diagnostics.

### `class DevCog(commands.Cog)`

**Scope:** `src/cogs/dev.py` · `module`

[Source](../src/cogs/dev.py#L28)

Owner-only maintenance, announcement, cache, and diagnostic controls.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L35)

Bind the running bot and register the announcement read button.

### `async def _owner_only(self, interaction: discord.Interaction) -> bool`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L40)

Authorize the bot owner and privately reject all other callers.

### `async def maintenance(self, interaction: discord.Interaction, enabled: bool, reason: app_commands.Range[str, 1, 500] | None = None) -> None`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L56)

Persist the maintenance state and reply with the new state.

### `async def announce(self, interaction: discord.Interaction, text: app_commands.Range[str, 1, 2000]) -> None`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L101)

Publish an announcement and reply with its identifier.

### `async def sync_cache(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L135)

Force a catalog refresh, clear cached storefronts, and report counts.

### `async def inspect(self, interaction: discord.Interaction, type: str, id: str) -> None`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L183)

Render the same diagnostics the old user and server commands showed.

### `async def _notify_moderation_user(self, user_id: int, *, unbanned: bool = False, reason: str | None) -> bool`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L220)

DM a moderated user the outcome and report whether it was delivered.

### `async def ban(self, interaction: discord.Interaction, type: str, id: str, reason: app_commands.Range[str, 1, 500] | None = None) -> None`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L278)

Ban a user or server, or apply a custom regex ban rule.

### `async def unban(self, interaction: discord.Interaction, type: str, id: str, reason: app_commands.Range[str, 1, 500] | None = None) -> None`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L368)

Unban a user or server, or remove a custom regex ban rule.

### `async def _ban_custom_pattern(self, interaction: discord.Interaction, pattern: str, reason: str | None) -> None`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L435)

Validate and persist a custom regex ban rule.

### `async def _unban_custom_pattern(self, interaction: discord.Interaction, pattern: str, reason: str | None) -> None`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L475)

Validate and deactivate a custom regex ban rule.

### `def _snowflake(value: str) -> int | None`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L518)

Parse a Discord snowflake, rejecting non-decimal or over-long values.

### `def _is_owner_id(self, user_id: int) -> bool`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L522)

Return whether an ID belongs to a configured or resolved bot owner.

### `async def _moderation_lines(self, target_type: str, target_id: int) -> list[str]`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L526)

Summarize the ban state and latest ban for an inspect card.

### `async def _user_card(self, user: discord.User) -> discord.Embed`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L544)

Build the retained user diagnostics shown by inspect.

### `async def _server_card(self, server: discord.Guild) -> discord.Embed`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L571)

Build the retained server diagnostics shown by inspect.

### `async def announcement_read(self, interaction: discord.Interaction, payload: str) -> None`

**Scope:** `src/cogs/dev.py` · `DevCog`

[Source](../src/cogs/dev.py#L606)

Record one read announcement and replace its message without the button.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/dev.py` · `module`

[Source](../src/cogs/dev.py#L625)

Register the owner-only operational controls with the bot.

## `src/cogs/events.py`

Discord event listeners for analytics and guild notifications.

### `class EventsCog(commands.Cog)`

**Scope:** `src/cogs/events.py` · `module`

[Source](../src/cogs/events.py#L24)

Record successful commands and report configured Discord lifecycle events.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/events.py` · `EventsCog`

[Source](../src/cogs/events.py#L27)

Bind event handlers to the running bot instance.

### `async def on_app_command_completion(self, interaction: discord.Interaction, command: app_commands.Command | app_commands.ContextMenu) -> None`

**Scope:** `src/cogs/events.py` · `EventsCog`

[Source](../src/cogs/events.py#L34)

Log completed commands; the command tree coordinates analytics with deletion.

### `async def on_guild_join(self, guild: discord.Guild) -> None`

**Scope:** `src/cogs/events.py` · `EventsCog`

[Source](../src/cogs/events.py#L48)

Welcome the guild in its system channel and log the join.

### `async def on_guild_remove(self, guild: discord.Guild) -> None`

**Scope:** `src/cogs/events.py` · `EventsCog`

[Source](../src/cogs/events.py#L61)

Send a summary to the channel configured for guild departures.

### `async def _log_guild_event(self, guild: discord.Guild, channel_id: int | None, title: str) -> None`

**Scope:** `src/cogs/events.py` · `EventsCog`

[Source](../src/cogs/events.py#L68)

Resolve a configured messageable channel and send a guild summary.

### `async def _welcome(self, guild: discord.Guild) -> None`

**Scope:** `src/cogs/events.py` · `EventsCog`

[Source](../src/cogs/events.py#L112)

Post the onboarding card to the guild's system channel when allowed.

### `async def _command_mentions(self) -> dict[str, str]`

**Scope:** `src/cogs/events.py` · `EventsCog`

[Source](../src/cogs/events.py#L177)

Fetch and cache clickable command mentions for the welcome card.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/events.py` · `module`

[Source](../src/cogs/events.py#L196)

Register the Discord event-listener cog with the bot.

## `src/cogs/extra.py`

General BotFragg commands for status, links, help, and shard health.

### `class ExtraCog(commands.Cog)`

**Scope:** `src/cogs/extra.py` · `module`

[Source](../src/cogs/extra.py#L53)

Provide public utility commands and the persistent shard-status message.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L56)

Store the bot and record when this cog started for the info command.

### `async def cog_load(self) -> None`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L77)

Start shard-status updates when their destination is configured.

### `async def cog_unload(self) -> None`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L82)

Cancel and await the shard-status task during extension shutdown.

### `async def ping(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L96)

Report Discord gateway latency and a live database probe duration.

### `async def botinfo(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L133)

Show recent public updates and BotFragg runtime information.

### `async def _latest_commit_summary(self, locale: discord.Locale) -> str`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L250)

Fetch and cache five public commits, formatting them per request locale.

### `def _public_links(self, locale: discord.Locale) -> discord.ui.View`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L333)

Build public links, defaulting the website to the project site.

### `def _help_category(command: app_commands.Command, translator: BotFraggTranslator, locale: discord.Locale) -> str`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L349)

Use each command's cog module to place it in a help category.

### `def _command_mentions(commands: list[app_commands.AppCommand]) -> dict[str, str]`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L369)

Return Discord-formatted mentions for all synced commands and subcommands.

### `async def help(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L396)

List registered slash commands by category in the embed description.

### `async def links(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L467)

Show the invite, project website, and any configured support or vote link.

### `async def vote(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L488)

Show the configured top.gg vote link.

### `async def donate(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L515)

Show the project's Ko-fi and GitHub Sponsors links as buttons.

### `async def shard_status(self) -> None`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L539)

Measure the shard-status job and preserve its existing retry behavior.

### `async def _update_shard_status(self) -> None`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L544)

Update or recreate the persistent embed containing per-shard health.

### `async def before_shard_status(self) -> None`

**Scope:** `src/cogs/extra.py` · `ExtraCog`

[Source](../src/cogs/extra.py#L603)

Wait for Discord readiness before the first shard-status update.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/extra.py` · `module`

[Source](../src/cogs/extra.py#L608)

Register the general utility cog with the bot.

## `src/cogs/tasks.py`

Background loops for daily alerts, upstream refresh, and Discord log delivery.

### `def _dm_locale(user: User | None) -> discord.Locale`

**Scope:** `src/cogs/tasks.py` · `module`

[Source](../src/cogs/tasks.py#L52)

Return the user's saved Discord locale, falling back to English if unknown.

### `class DiscordLogHandler(logging.Handler)`

**Scope:** `src/cogs/tasks.py` · `module`

[Source](../src/cogs/tasks.py#L94)

Buffer privacy-filtered plain log lines for periodic Discord delivery.

### `def __init__(self) -> None`

**Scope:** `src/cogs/tasks.py` · `DiscordLogHandler`

[Source](../src/cogs/tasks.py#L97)

Create a bounded log buffer using BotFragg's privacy-aware formatter.

### `def emit(self, record: logging.LogRecord) -> None`

**Scope:** `src/cogs/tasks.py` · `DiscordLogHandler`

[Source](../src/cogs/tasks.py#L103)

Format a log record into the buffer or delegate failures to logging.

### `class TasksCog(commands.Cog)`

**Scope:** `src/cogs/tasks.py` · `module`

[Source](../src/cogs/tasks.py#L115)

Own periodic application jobs and stop them cleanly when unloaded.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L118)

Set job intervals from settings and prepare the optional log handler.

### `async def cog_load(self) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L157)

Start background loops and attach the log handler when configured.

### `async def cog_unload(self) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L171)

Cancel and await all active loops, then detach the root log handler.

### `async def daily_alerts(self) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L196)

Run the daily shop and skin-alert job.

### `async def run_alerts(self) -> dict[str, int]`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L208)

Process eligible users' shops and return counts for the completed run.

### `async def _skip_banned(self, user_id: int) -> bool`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L230)

Refresh with the shorter daily window and report whether the user is blocked.

### `async def analytics_retention(self) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L238)

Delete expired command analytics and storefront observations.

### `async def topgg_stats(self) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L252)

Post the guild and shard counts to top.gg while a token is configured.

### `async def _deliver_daily_alert_result(self, user: User, matches: list[tuple[Alert, Offer]], daily_shop: tuple[Account, ShopData] | None) -> int`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L269)

Deliver a user's matches together and their daily shop separately.

### `async def _send_alerts(self, target: discord.User | discord.Member, matches: list[tuple[Alert, Offer]], locale: discord.Locale, currency: str) -> bool`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L301)

Send a user's matching skins with an account-specific button for each.

### `async def _send_daily_shop(self, target: discord.User | discord.Member, user: User, account: Account, shop: ShopData) -> bool`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L379)

DM the selected account's daily shop and report delivery success.

### `async def _credentials_expired(self, user: User, names: list[str]) -> int`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L459)

List the affected Riot accounts in one private login reminder.

### `async def version_refresh(self) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L494)

Refresh the Riot client version, the catalog, and the game metadata.

### `async def log_flush(self) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L514)

Measure log delivery, preserving the queue after Discord failures.

### `def _take_log_batch(self) -> list[str]`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L519)

Take the next code-block message body from buffered log lines.

### `def _requeue_log_batch(self, lines: list[str]) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L534)

Restore a failed batch without dropping newer buffered log lines.

### `async def _flush_logs(self) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L548)

Send buffered log lines to Discord and requeue them after delivery failures.

### `async def health_watch(self) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L603)

Publish Discord, database, and scheduled-job health for Docker and operators.

### `async def rotate_presence(self) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L654)

Rotate the bot's presence through the shuffled status texts.

### `def _next_presence(self) -> tuple[discord.ActivityType, str]`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L664)

Return the next text, cycling activity types so each stays balanced.

### `def _refill_presence_queues(self) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L676)

Shuffle each type's texts and choose a fresh rotating type order.

### `async def before_jobs(self) -> None`

**Scope:** `src/cogs/tasks.py` · `TasksCog`

[Source](../src/cogs/tasks.py#L698)

Wait for Discord readiness before starting any background job.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/tasks.py` · `module`

[Source](../src/cogs/tasks.py#L703)

Register the background-task cog with the bot.

## `src/cogs/valorant/__init__.py`

Initial-release VALORANT command cogs.

## `src/cogs/valorant/accounts.py`

Slash commands for selecting, listing, and paging through linked accounts.

### `class AccountsCog(commands.Cog)`

**Scope:** `src/cogs/valorant/accounts.py` · `module`

[Source](../src/cogs/valorant/accounts.py#L38)

Present a user's linked Riot accounts and handle account selection.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/accounts.py` · `AccountsCog`

[Source](../src/cogs/valorant/accounts.py#L41)

Register persistent pagination and account selection controls.

### `async def account_autocomplete(self, interaction: discord.Interaction, current: str) -> list[app_commands.Choice[str]]`

**Scope:** `src/cogs/valorant/accounts.py` · `AccountsCog`

[Source](../src/cogs/valorant/accounts.py#L47)

Return up to 25 of the caller's accounts matching the typed name.

### `def _accounts_view(self, user: User, accounts: list[Account], locale: discord.Locale, page: int = 0, *, hide_ign: bool = False) -> tuple[discord.Embed, discord.ui.View | None]`

**Scope:** `src/cogs/valorant/accounts.py` · `AccountsCog`

[Source](../src/cogs/valorant/accounts.py#L55)

Use the same page, name visibility and selection for the list and menu.

### `async def account(self, interaction: discord.Interaction, account: str) -> None`

**Scope:** `src/cogs/valorant/accounts.py` · `AccountsCog`

[Source](../src/cogs/valorant/accounts.py#L137)

Switch the caller's active account using an autocomplete selection.

### `async def accounts(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/accounts.py` · `AccountsCog`

[Source](../src/cogs/valorant/accounts.py#L199)

Show the caller's accounts privately when their name-hiding preference is on.

### `async def accounts_page(self, interaction: discord.Interaction, payload: str) -> None`

**Scope:** `src/cogs/valorant/accounts.py` · `AccountsCog`

[Source](../src/cogs/valorant/accounts.py#L224)

Switch or page through owned accounts, respecting current name privacy.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/accounts.py` · `module`

[Source](../src/cogs/valorant/accounts.py#L275)

Register the linked-account commands and component handlers.

## `src/cogs/valorant/alerts.py`

Commands for creating, viewing, removing, and testing skin alerts.

### `class AlertsCog(commands.Cog)`

**Scope:** `src/cogs/valorant/alerts.py` · `module`

[Source](../src/cogs/valorant/alerts.py#L48)

Manage owner-scoped alert records and their persistent Discord controls.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/alerts.py` · `AlertsCog`

[Source](../src/cogs/valorant/alerts.py#L51)

Bind the bot and register persistent alert-management actions.

### `async def skin_autocomplete(self, interaction: discord.Interaction, current: str) -> list[app_commands.Choice[str]]`

**Scope:** `src/cogs/valorant/alerts.py` · `AlertsCog`

[Source](../src/cogs/valorant/alerts.py#L57)

Return catalog skin matches suitable for Discord's autocomplete limit.

### `async def account_autocomplete(self, interaction: discord.Interaction, current: str) -> list[app_commands.Choice[str]]`

**Scope:** `src/cogs/valorant/alerts.py` · `AlertsCog`

[Source](../src/cogs/valorant/alerts.py#L74)

Offer the caller's linked accounts and a one-time all-accounts choice.

### `async def alert(self, interaction: discord.Interaction, skin: str, account: str | None = None) -> None`

**Scope:** `src/cogs/valorant/alerts.py` · `AlertsCog`

[Source](../src/cogs/valorant/alerts.py#L107)

Add a skin alert for the requested account or the user's saved default.

### `async def alerts(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/alerts.py` · `AlertsCog`

[Source](../src/cogs/valorant/alerts.py#L177)

Show the caller's paginated alerts and owner-bound management controls.

### `def _created_embed(self, skin: Skin, locale: discord.Locale) -> discord.Embed`

**Scope:** `src/cogs/valorant/alerts.py` · `AlertsCog`

[Source](../src/cogs/valorant/alerts.py#L191)

Build the confirmation card for a newly created skin alert.

### `def _skin_name(self, skin: Skin | None, locale: discord.Locale) -> str`

**Scope:** `src/cogs/valorant/alerts.py` · `AlertsCog`

[Source](../src/cogs/valorant/alerts.py#L203)

Return the plain localized skin name without its tier emoji.

### `def _skin_display_name(self, skin: Skin | None, locale: discord.Locale) -> str`

**Scope:** `src/cogs/valorant/alerts.py` · `AlertsCog`

[Source](../src/cogs/valorant/alerts.py#L211)

Return a skin name prefixed with its tier emoji, if one exists.

### `def _skin_emoji(self, skin: Skin | None) -> str | None`

**Scope:** `src/cogs/valorant/alerts.py` · `AlertsCog`

[Source](../src/cogs/valorant/alerts.py#L219)

Return a button emoji for a skin tier when one is available.

### `async def manager_view(self, user_id: int, page: int, locale: discord.Locale, *, anchor_id: int | None = None, forward: bool = True, inclusive: bool = False) -> tuple[discord.Embed, discord.ui.View | None]`

**Scope:** `src/cogs/valorant/alerts.py` · `AlertsCog`

[Source](../src/cogs/valorant/alerts.py#L225)

Render one alert page with per-alert removal and optional page controls.

### `async def remove_alert(self, interaction: discord.Interaction, payload: str) -> None`

**Scope:** `src/cogs/valorant/alerts.py` · `AlertsCog`

[Source](../src/cogs/valorant/alerts.py#L298)

Remove the selected owner-scoped alert and refresh or dismiss its controls.

### `async def alert_page(self, interaction: discord.Interaction, payload: str) -> None`

**Scope:** `src/cogs/valorant/alerts.py` · `AlertsCog`

[Source](../src/cogs/valorant/alerts.py#L373)

Validate a page payload and update the alert-management message.

### `async def testalerts(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/alerts.py` · `AlertsCog`

[Source](../src/cogs/valorant/alerts.py#L410)

Send a test DM, using the caller's live alert when one exists.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/alerts.py` · `module`

[Source](../src/cogs/valorant/alerts.py#L526)

Register the skin-alert commands and their persistent handlers.

## `src/cogs/valorant/battlepass.py`

Commands and embed builders for VALORANT battlepass and mission progress.

### `class BattlepassCog(commands.Cog)`

**Scope:** `src/cogs/valorant/battlepass.py` · `module`

[Source](../src/cogs/valorant/battlepass.py#L45)

Display the caller's current battlepass level and mission progress.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/battlepass.py` · `BattlepassCog`

[Source](../src/cogs/valorant/battlepass.py#L48)

Bind the bot's gameplay, account, and emoji services.

### `async def battlepass(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/battlepass.py` · `BattlepassCog`

[Source](../src/cogs/valorant/battlepass.py#L58)

Fetch and display the active battlepass for the caller's selected account.

### `async def missions(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/battlepass.py` · `BattlepassCog`

[Source](../src/cogs/valorant/battlepass.py#L95)

Show the selected account's daily and weekly mission progress privately.

### `def _missions_card(missions: list[MissionProgress], filled_bar: str = '█', empty_bar: str = '░', *, translator: BotFraggTranslator, locale: discord.Locale) -> discord.Embed`

**Scope:** `src/cogs/valorant/battlepass.py` · `BattlepassCog`

[Source](../src/cogs/valorant/battlepass.py#L125)

Group mission entries by type and expiry and render progress bars.

### `def _battlepass_card(player: str, data: BattlepassProgress, filled_bar: str = '█', empty_bar: str = '░', *, emoji_service: ApplicationEmojiService | None = None, translator: BotFraggTranslator, locale: discord.Locale) -> discord.Embed`

**Scope:** `src/cogs/valorant/battlepass.py` · `BattlepassCog`

[Source](../src/cogs/valorant/battlepass.py#L217)

Render the active act, current tier, next reward, and XP progress bar.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/battlepass.py` · `module`

[Source](../src/cogs/valorant/battlepass.py#L287)

Register the battlepass and mission commands.

## `src/cogs/valorant/crosshair.py`

Commands for viewing and sharing the caller's VALORANT crosshairs.

### `def _share_target(interaction: discord.Interaction) -> tuple[discord.abc.Messageable | None, str | None]`

**Scope:** `src/cogs/valorant/crosshair.py` · `module`

[Source](../src/cogs/valorant/crosshair.py#L35)

Return a channel that accepts a public card, or the matching error key.

### `class CrosshairView(discord.ui.View)`

**Scope:** `src/cogs/valorant/crosshair.py` · `module`

[Source](../src/cogs/valorant/crosshair.py#L58)

Owner-scoped profile selector for one crosshair message.

### `def __init__(self, cog: CrosshairCog, interaction: discord.Interaction, account: Account, profiles: Sequence[CrosshairProfile], selected: CrosshairProfile) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairView`

[Source](../src/cogs/valorant/crosshair.py#L61)

Build the selector from the caller's profiles.

### `async def interaction_check(self, interaction: discord.Interaction[Any]) -> bool`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairView`

[Source](../src/cogs/valorant/crosshair.py#L94)

Block this control while maintenance or a moderation ban applies.

### `def _visible(profiles: Sequence[CrosshairProfile]) -> list[CrosshairProfile]`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairView`

[Source](../src/cogs/valorant/crosshair.py#L99)

Keep the current profile first and cap the menu at Discord's limit.

### `async def _owned_account(self, interaction: discord.Interaction) -> Account | None`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairView`

[Source](../src/cogs/valorant/crosshair.py#L109)

Recheck that the caller still owns this account, or report an error.

### `async def profile_selected(self, interaction: discord.Interaction, index: int) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairView`

[Source](../src/cogs/valorant/crosshair.py#L121)

Recheck ownership and edit the message with the chosen profile.

### `async def refresh_profiles(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairView`

[Source](../src/cogs/valorant/crosshair.py#L158)

Refetch the profiles from Riot, update the cache, and redraw the message.

### `async def share_preview(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairView`

[Source](../src/cogs/valorant/crosshair.py#L198)

Show a private preview of the public share card.

### `class ShareButton(discord.ui.Button[CrosshairView])`

**Scope:** `src/cogs/valorant/crosshair.py` · `module`

[Source](../src/cogs/valorant/crosshair.py#L232)

Open the private preview for a public crosshair share.

### `def __init__(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `ShareButton`

[Source](../src/cogs/valorant/crosshair.py#L235)

Label the button in the interaction's locale.

### `async def callback(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `ShareButton`

[Source](../src/cogs/valorant/crosshair.py#L243)

Open the share preview for the selected profile.

### `class RefreshButton(discord.ui.Button[CrosshairView])`

**Scope:** `src/cogs/valorant/crosshair.py` · `module`

[Source](../src/cogs/valorant/crosshair.py#L250)

Refetch the caller's profiles and redraw the message.

### `def __init__(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `RefreshButton`

[Source](../src/cogs/valorant/crosshair.py#L253)

Label the button in the interaction's locale.

### `async def callback(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `RefreshButton`

[Source](../src/cogs/valorant/crosshair.py#L261)

Refresh the owner's cached profiles from Riot.

### `class ShareConfirmView(discord.ui.View)`

**Scope:** `src/cogs/valorant/crosshair.py` · `module`

[Source](../src/cogs/valorant/crosshair.py#L268)

Confirm and post a public crosshair card.

### `def __init__(self, cog: CrosshairCog, profile: CrosshairProfile, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `ShareConfirmView`

[Source](../src/cogs/valorant/crosshair.py#L271)

Bind the profile to share and localize the two buttons.

### `async def interaction_check(self, interaction: discord.Interaction[Any]) -> bool`

**Scope:** `src/cogs/valorant/crosshair.py` · `ShareConfirmView`

[Source](../src/cogs/valorant/crosshair.py#L285)

Block this control while maintenance or a moderation ban applies.

### `async def post(self, interaction: discord.Interaction[Any], _button: discord.ui.Button) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `ShareConfirmView`

[Source](../src/cogs/valorant/crosshair.py#L291)

Post the previewed crosshair to the current channel.

### `async def cancel(self, interaction: discord.Interaction[Any], _button: discord.ui.Button) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `ShareConfirmView`

[Source](../src/cogs/valorant/crosshair.py#L350)

Dismiss the preview without posting anything.

### `class CrosshairSelect(discord.ui.Select)`

**Scope:** `src/cogs/valorant/crosshair.py` · `module`

[Source](../src/cogs/valorant/crosshair.py#L371)

Select one crosshair profile from the owner's saved profiles.

### `def __init__(self, interaction: discord.Interaction, options: list[discord.SelectOption]) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairSelect`

[Source](../src/cogs/valorant/crosshair.py#L374)

Build the selector with the interaction's localized placeholder.

### `async def callback(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairSelect`

[Source](../src/cogs/valorant/crosshair.py#L383)

Forward the selection to the owning view.

### `class CrosshairCog(commands.Cog)`

**Scope:** `src/cogs/valorant/crosshair.py` · `module`

[Source](../src/cogs/valorant/crosshair.py#L390)

View and export the caller's VALORANT crosshair profiles.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairCog`

[Source](../src/cogs/valorant/crosshair.py#L401)

Bind the bot's crosshair service and start the share cooldown map.

### `async def crosshair_view(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairCog`

[Source](../src/cogs/valorant/crosshair.py#L413)

Show the caller's current crosshair, its code, and a profile menu.

### `async def build_card(self, interaction: discord.Interaction, account: Account, profiles: Sequence[CrosshairProfile], profile: CrosshairProfile) -> tuple[discord.Embed, discord.File, CrosshairView]`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairCog`

[Source](../src/cogs/valorant/crosshair.py#L442)

Render one profile into an embed, attachment, and selector view.

### `async def render_card(self, interaction: discord.Interaction, profile: CrosshairProfile, *, locale: discord.Locale | str | None = None) -> tuple[discord.Embed, bytes]`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairCog`

[Source](../src/cogs/valorant/crosshair.py#L463)

Render one profile into an embed and PNG bytes.

### `def share_footer(self, interaction: discord.Interaction) -> str`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairCog`

[Source](../src/cogs/valorant/crosshair.py#L491)

Return the English footer used on every public share card.

### `def share_cooldown_remaining(self, user_id: int) -> int`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairCog`

[Source](../src/cogs/valorant/crosshair.py#L499)

Return the seconds left before this user may share again.

### `def mark_shared(self, user_id: int) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairCog`

[Source](../src/cogs/valorant/crosshair.py#L506)

Reserve a user's share slot and bound the tracking map.

### `def clear_shared(self, user_id: int) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `CrosshairCog`

[Source](../src/cogs/valorant/crosshair.py#L515)

Release a reserved share slot after a failed post.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/crosshair.py` · `module`

[Source](../src/cogs/valorant/crosshair.py#L520)

Register the crosshair command group.

## `src/cogs/valorant/loadout.py`

Commands for viewing a linked account's equipped VALORANT loadout.

### `class LoadoutCog(commands.Cog)`

**Scope:** `src/cogs/valorant/loadout.py` · `module`

[Source](../src/cogs/valorant/loadout.py#L55)

Display the caller's equipped skins, variants, and gun buddies.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/loadout.py` · `LoadoutCog`

[Source](../src/cogs/valorant/loadout.py#L58)

Bind the bot and register the inspect-video selects.

### `async def loadout(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/loadout.py` · `LoadoutCog`

[Source](../src/cogs/valorant/loadout.py#L71)

Show the caller's equipped themed skins.

### `async def loadout_video(self, interaction: discord.Interaction, payload: str) -> None`

**Scope:** `src/cogs/valorant/loadout.py` · `LoadoutCog`

[Source](../src/cogs/valorant/loadout.py#L168)

Open a private level and chroma menu for one equipped skin.

### `async def loadout_variant(self, interaction: discord.Interaction, payload: str) -> None`

**Scope:** `src/cogs/valorant/loadout.py` · `LoadoutCog`

[Source](../src/cogs/valorant/loadout.py#L181)

Privately return the selected level or chroma inspect video.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/loadout.py` · `module`

[Source](../src/cogs/valorant/loadout.py#L195)

Register the loadout command.

## `src/cogs/valorant/login.py`

Private Riot sign-in flow using an authorization link and callback modal.

### `def _login_lock(user_id: int) -> asyncio.Lock`

**Scope:** `src/cogs/valorant/login.py` · `module`

[Source](../src/cogs/valorant/login.py#L31)

Serialize one user's login submissions so quota checks stay atomic.

### `class LoginModal(discord.ui.Modal)`

**Scope:** `src/cogs/valorant/login.py` · `module`

[Source](../src/cogs/valorant/login.py#L36)

Collect the redirect URL returned after a user signs in with Riot.

### `def __init__(self, bot: BotFraggBot, locale: discord.Locale) -> None`

**Scope:** `src/cogs/valorant/login.py` · `LoginModal`

[Source](../src/cogs/valorant/login.py#L39)

Set a five-minute timeout and retain the authentication service owner.

### `async def interaction_check(self, interaction: discord.Interaction[Any]) -> bool`

**Scope:** `src/cogs/valorant/login.py` · `LoginModal`

[Source](../src/cogs/valorant/login.py#L53)

Block this modal while maintenance or a moderation ban applies.

### `async def on_submit(self, interaction: discord.Interaction[Any]) -> None`

**Scope:** `src/cogs/valorant/login.py` · `LoginModal`

[Source](../src/cogs/valorant/login.py#L57)

Redeem the submitted callback and privately report the login result.

### `async def on_error(self, interaction: discord.Interaction, error: Exception, _item: discord.ui.Item | None = None, /) -> None`

**Scope:** `src/cogs/valorant/login.py` · `LoginModal`

[Source](../src/cogs/valorant/login.py#L135)

Report unexpected login-form failures without exposing their details.

### `class LoginCog(commands.Cog)`

**Scope:** `src/cogs/valorant/login.py` · `module`

[Source](../src/cogs/valorant/login.py#L146)

Start Riot sign-in and open the callback URL entry modal.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/login.py` · `LoginCog`

[Source](../src/cogs/valorant/login.py#L149)

Bind the bot and register the persistent login actions.

### `async def login(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/login.py` · `LoginCog`

[Source](../src/cogs/valorant/login.py#L162)

Start a nonce-bound login; account creation limits belong to auth.

### `async def login_start(self, interaction: discord.Interaction, _: str) -> None`

**Scope:** `src/cogs/valorant/login.py` · `LoginCog`

[Source](../src/cogs/valorant/login.py#L166)

Reopen the login instructions from an expired-session notice.

### `async def _send_login_instructions(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/login.py` · `LoginCog`

[Source](../src/cogs/valorant/login.py#L170)

Send a fresh authorization link and the callback-paste controls privately.

### `async def login_modal(self, interaction: discord.Interaction, _: str) -> None`

**Scope:** `src/cogs/valorant/login.py` · `LoginCog`

[Source](../src/cogs/valorant/login.py#L211)

Open the modal where the caller pastes Riot's redirect URL.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/login.py` · `module`

[Source](../src/cogs/valorant/login.py#L216)

Register the Riot login command and modal handler.

## `src/cogs/valorant/logout.py`

Commands for clearing Riot credentials or deleting stored account data.

### `class LogoutCog(commands.Cog)`

**Scope:** `src/cogs/valorant/logout.py` · `module`

[Source](../src/cogs/valorant/logout.py#L20)

Let users disconnect Riot credentials or delete their account data.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/logout.py` · `LogoutCog`

[Source](../src/cogs/valorant/logout.py#L23)

Bind the bot's account, authentication, and storefront services.

### `async def account_autocomplete(self, interaction: discord.Interaction, current: str) -> list[app_commands.Choice[str]]`

**Scope:** `src/cogs/valorant/logout.py` · `LogoutCog`

[Source](../src/cogs/valorant/logout.py#L27)

Return the caller's linked accounts for the logout command.

### `async def logout(self, interaction: discord.Interaction, account: str | None = None) -> None`

**Scope:** `src/cogs/valorant/logout.py` · `LogoutCog`

[Source](../src/cogs/valorant/logout.py#L52)

Clear Riot credentials for one linked account while preserving its settings.

### `async def deletedata(self, interaction: discord.Interaction, confirm: bool) -> None`

**Scope:** `src/cogs/valorant/logout.py` · `LogoutCog`

[Source](../src/cogs/valorant/logout.py#L105)

Permanently delete the caller's account data and clear cached storefronts.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/logout.py` · `module`

[Source](../src/cogs/valorant/logout.py#L149)

Register the account logout and account-data deletion commands.

## `src/cogs/valorant/penalties.py`

Private command for viewing Riot matchmaking penalties.

### `class PenaltiesCog(commands.Cog)`

**Scope:** `src/cogs/valorant/penalties.py` · `module`

[Source](../src/cogs/valorant/penalties.py#L24)

Display matchmaking penalties for the caller's selected VALORANT account.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/penalties.py` · `PenaltiesCog`

[Source](../src/cogs/valorant/penalties.py#L27)

Bind the gameplay service and register pagination handling.

### `async def penalties(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/penalties.py` · `PenaltiesCog`

[Source](../src/cogs/valorant/penalties.py#L39)

Show Riot penalties privately for the caller's selected account.

### `async def _render(self, interaction: discord.Interaction, account: Account, penalties: list[Penalty], page: int, *, edit: bool) -> None`

**Scope:** `src/cogs/valorant/penalties.py` · `PenaltiesCog`

[Source](../src/cogs/valorant/penalties.py#L54)

Reload the owned account and render or edit one penalties page.

### `async def penalties_page(self, interaction: discord.Interaction, payload: str) -> None`

**Scope:** `src/cogs/valorant/penalties.py` · `PenaltiesCog`

[Source](../src/cogs/valorant/penalties.py#L90)

Validate pagination data, reload its owned account, and edit the page.

### `def _penalties_page(owner_id: int, account: Account, player: str, penalties: list[Penalty], page: int, translator: BotFraggTranslator, locale: discord.Locale) -> tuple[discord.Embed, discord.ui.View | None]`

**Scope:** `src/cogs/valorant/penalties.py` · `module`

[Source](../src/cogs/valorant/penalties.py#L118)

Build one five-penalty embed page and owner-bound navigation controls.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/penalties.py` · `module`

[Source](../src/cogs/valorant/penalties.py#L235)

Register the private matchmaking-penalties command.

## `src/cogs/valorant/profile.py`

Commands for viewing a linked account's VALORANT profile card.

### `class ProfileCog(commands.Cog)`

**Scope:** `src/cogs/valorant/profile.py` · `module`

[Source](../src/cogs/valorant/profile.py#L39)

Display the caller's rank, level, and most recent matches.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/profile.py` · `ProfileCog`

[Source](../src/cogs/valorant/profile.py#L42)

Bind the bot's profile, match, catalog, and emoji services.

### `async def profile(self, interaction: discord.Interaction, user: discord.User | None = None) -> None`

**Scope:** `src/cogs/valorant/profile.py` · `ProfileCog`

[Source](../src/cogs/valorant/profile.py#L63)

Show the caller's or another user's shared profile card.

### `async def _ranked_changes(self, account: Account, matches: list[MatchSummary]) -> dict[str, int]`

**Scope:** `src/cogs/valorant/profile.py` · `ProfileCog`

[Source](../src/cogs/valorant/profile.py#L165)

Return the RR change per shown match, tolerating unavailable data.

### `def _claim_foreign_view(self, user_id: int) -> int`

**Scope:** `src/cogs/valorant/profile.py` · `ProfileCog`

[Source](../src/cogs/valorant/profile.py#L176)

Reserve a third-party view slot, returning the wait when one is active.

### `def _profile_card(player: str, account: Account, data: PlayerProfile, matches: list[MatchSummary], *, ranked: dict[str, int], card_art: Accessory | None, title_text: str | None, rank_names: dict[int, dict[str, str]], map_names: dict[str, dict[str, str]], act_names: dict[str, str], emoji_service: ApplicationEmojiService, translator: BotFraggTranslator, locale: discord.Locale, filled_bar: str = '█', empty_bar: str = '░') -> discord.Embed`

**Scope:** `src/cogs/valorant/profile.py` · `ProfileCog`

[Source](../src/cogs/valorant/profile.py#L190)

Render the rank, level, and recent-match blocks of a profile card.

### `def _match_block(summary: MatchSummary, *, puuid: str, map_names: dict[str, dict[str, str]], rr_change: int | None = None, emoji_service: ApplicationEmojiService, translator: BotFraggTranslator, locale: discord.Locale) -> str`

**Scope:** `src/cogs/valorant/profile.py` · `module`

[Source](../src/cogs/valorant/profile.py#L285)

Render one match as a result line and an indented stat line.

### `def _map_name(map_id: str | None, map_names: dict[str, dict[str, str]], locale: discord.Locale) -> str`

**Scope:** `src/cogs/valorant/profile.py` · `module`

[Source](../src/cogs/valorant/profile.py#L336)

Return the localized map name for Riot's map path or identifier.

### `def _log_emoji_failure(task: asyncio.Task[None]) -> None`

**Scope:** `src/cogs/valorant/profile.py` · `module`

[Source](../src/cogs/valorant/profile.py#L347)

Log an emoji-creation failure instead of leaving the task exception unread.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/profile.py` · `module`

[Source](../src/cogs/valorant/profile.py#L353)

Register the profile command.

## `src/cogs/valorant/settings.py`

Private commands for viewing and changing user display and shop preferences.

### `class SettingsCog(commands.Cog)`

**Scope:** `src/cogs/valorant/settings.py` · `module`

[Source](../src/cogs/valorant/settings.py#L42)

Present user preferences and handle their owner-scoped select menu.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/settings.py` · `SettingsCog`

[Source](../src/cogs/valorant/settings.py#L53)

Bind the bot and register the persistent preference-selection action.

### `async def disable_daily_shop(self, interaction: discord.Interaction, _payload: str) -> None`

**Scope:** `src/cogs/valorant/settings.py` · `SettingsCog`

[Source](../src/cogs/valorant/settings.py#L59)

Turn off daily shop DMs without changing any saved skin alerts.

### `async def settings_view(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/settings.py` · `SettingsCog`

[Source](../src/cogs/valorant/settings.py#L80)

Open the caller's interactive preferences in a private response.

### `async def _show_settings(self, interaction: discord.Interaction, *, edit: bool) -> None`

**Scope:** `src/cogs/valorant/settings.py` · `SettingsCog`

[Source](../src/cogs/valorant/settings.py#L85)

Show current values and the explicit change each menu item will make.

### `async def settings_set(self, interaction: discord.Interaction, setting: app_commands.Choice[str]) -> None`

**Scope:** `src/cogs/valorant/settings.py` · `SettingsCog`

[Source](../src/cogs/valorant/settings.py#L152)

Present Yes/No options for the caller's selected preference.

### `async def setting_selected(self, interaction: discord.Interaction, payload: str) -> None`

**Scope:** `src/cogs/valorant/settings.py` · `SettingsCog`

[Source](../src/cogs/valorant/settings.py#L187)

Validate and persist a setting selection, then update its confirmation.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/settings.py` · `module`

[Source](../src/cogs/valorant/settings.py#L232)

Register the user preference commands and selection handler.

## `src/cogs/valorant/shop.py`

Commands for skin shops, featured bundles, and balances.

### `class ShopCog(commands.Cog)`

**Scope:** `src/cogs/valorant/shop.py` · `module`

[Source](../src/cogs/valorant/shop.py#L62)

Show shops and bundles for the caller's linked account.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L65)

Bind the bot and register persistent shop-mode and account actions.

### `async def shop(self, interaction: discord.Interaction, user: discord.User | None = None) -> None`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L89)

Show a shop after rechecking its original account and current privacy.

### `def shop_view(self, data: ShopData, username: str, owner_id: int, puuid: str, *, accounts: Sequence[Account], vp: str, hide_ign: bool = False, locale: discord.Locale) -> tuple[list[discord.Embed], discord.ui.View]`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L170)

Render daily shop cards and controls without further preparation waits.

### `async def bundles(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L232)

Show the selected account's current featured bundle offers and controls.

### `async def featured_bundles_view(self, data: ShopData, owner_id: int, puuid: str, *, locale: discord.Locale, selected_id: str | None = None, show_shop_button: bool = False) -> tuple[list[discord.Embed], discord.ui.View]`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L257)

Build current featured bundles with shop-style cards and controls.

### `def _bundle_metadata(self, offer: FeaturedBundle, locale: discord.Locale) -> Bundle`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L356)

Resolve static bundle metadata or provide a safe live-offer fallback.

### `def _featured_price(self, offer: FeaturedBundle, vp: str, locale: discord.Locale) -> str`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L370)

Format only Riot-supplied VP totals, retaining exact discount values.

### `async def _featured_item_embed(self, item: FeaturedBundleItem, vp: str, locale: discord.Locale) -> discord.Embed | None`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L391)

Render one live bundle item in the shop's card, tier, and price style.

### `async def _featured_bundle_embeds(self, offer: FeaturedBundle, locale: discord.Locale) -> list[discord.Embed]`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L459)

Render a bundle summary and up to nine shop-style item cards.

### `async def shop_mode(self, interaction: discord.Interaction, payload: str) -> None`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L525)

Render the selected daily, Night Market, accessory, or bundle mode.

### `def _accessory_embeds(self, locale: discord.Locale, username: str, expires: int | None, offers: Sequence[AccessoryOffer], currency: str) -> list[discord.Embed]`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L638)

Build accessory cards with localized prices and an owned-items note.

### `async def shop_bundle(self, interaction: discord.Interaction, payload: str) -> None`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L690)

Revalidate a selected featured bundle against the caller's account and view.

### `async def shop_skin(self, interaction: discord.Interaction, payload: str) -> None`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L747)

Open a private level/chroma menu for a skin offered in this message.

### `async def shop_variant(self, interaction: discord.Interaction, payload: str) -> None`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L758)

Privately return a selected video only when it belongs to that skin.

### `async def shop_account(self, interaction: discord.Interaction, payload: str) -> None`

**Scope:** `src/cogs/valorant/shop.py` · `ShopCog`

[Source](../src/cogs/valorant/shop.py#L771)

Validate the selected account and reopen the corresponding shop mode.

### `class NightMarketCog(commands.Cog)`

**Scope:** `src/cogs/valorant/shop.py` · `module`

[Source](../src/cogs/valorant/shop.py#L787)

Display discounted Night Market offers for the selected Riot account.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/shop.py` · `NightMarketCog`

[Source](../src/cogs/valorant/shop.py#L790)

Bind the shared shop, account, and emoji services.

### `async def nightmarket(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/shop.py` · `NightMarketCog`

[Source](../src/cogs/valorant/shop.py#L801)

Fetch and render Night Market offers or report that none are active.

### `class BalanceCog(commands.Cog)`

**Scope:** `src/cogs/valorant/shop.py` · `module`

[Source](../src/cogs/valorant/shop.py#L846)

Display the selected account's three VALORANT wallet balances.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/shop.py` · `BalanceCog`

[Source](../src/cogs/valorant/shop.py#L849)

Bind the shared shop and user-preference services.

### `async def balance(self, interaction: discord.Interaction) -> None`

**Scope:** `src/cogs/valorant/shop.py` · `BalanceCog`

[Source](../src/cogs/valorant/shop.py#L860)

Fetch and display VP, Radianite, and Kingdom Credit balances.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/shop.py` · `module`

[Source](../src/cogs/valorant/shop.py#L914)

Register the shop, Night Market, and wallet-balance cogs.

## `src/cogs/valorant/status.py`

Public VALORANT service status for a selected region.

### `def _entry_field(entry: StatusEntry) -> tuple[str, str]`

**Scope:** `src/cogs/valorant/status.py` · `module`

[Source](../src/cogs/valorant/status.py#L25)

Format one status entry as an embed field name and value.

### `class StatusCog(commands.Cog)`

**Scope:** `src/cogs/valorant/status.py` · `module`

[Source](../src/cogs/valorant/status.py#L42)

Show Riot's public VALORANT service status.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/status.py` · `StatusCog`

[Source](../src/cogs/valorant/status.py#L45)

Bind the bot's status service.

### `async def status(self, interaction: discord.Interaction, region: str | None = None) -> None`

**Scope:** `src/cogs/valorant/status.py` · `StatusCog`

[Source](../src/cogs/valorant/status.py#L71)

Show incidents and maintenance reported for one region.

### `async def setup(bot: BotFraggBot) -> None`

**Scope:** `src/cogs/valorant/status.py` · `module`

[Source](../src/cogs/valorant/status.py#L100)

Register the public status command.

## `src/config.py`

Environment-backed settings, validation helpers, and repository paths.

### `def _bool(name: str, default: bool) -> bool`

**Scope:** `src/config.py` · `module`

[Source](../src/config.py#L20)

Parse a named environment variable as a strict boolean or use its default.

### `def _int(name: str, default: int, minimum: int = 0) -> int`

**Scope:** `src/config.py` · `module`

[Source](../src/config.py#L33)

Parse an integer setting and reject values below its configured minimum.

### `def _optional_int(name: str, *, maximum: int | None = None) -> int | None`

**Scope:** `src/config.py` · `module`

[Source](../src/config.py#L41)

Return a bounded optional positive integer setting, or ``None`` when blank.

### `def _optional_url(name: str) -> str | None`

**Scope:** `src/config.py` · `module`

[Source](../src/config.py#L55)

Validate and return an optional absolute HTTP(S) URL without userinfo.

### `def _optional_str(name: str) -> str | None`

**Scope:** `src/config.py` · `module`

[Source](../src/config.py#L77)

Return a stripped optional string setting, or None when unset.

### `def _time(name: str, default: str) -> time`

**Scope:** `src/config.py` · `module`

[Source](../src/config.py#L83)

Parse an HH:MM or HH:MM:SS setting as a UTC wall-clock time.

### `class Settings`

**Scope:** `src/config.py` · `module`

[Source](../src/config.py#L95)

Immutable runtime configuration populated from environment variables.

### `def from_env(cls, *, require_secrets: bool = True) -> Settings`

**Scope:** `src/config.py` · `Settings`

[Source](../src/config.py#L132)

Load settings, validate URLs and limits, and optionally require secrets.


**Args**
- **`require_secrets`** — Require the Discord token and Fernet encryption key.

Returns
-------
A validated settings instance for the current process.

Raises
------
ValueError: If an environment value is malformed or required data is missing.

## `src/database.py`

Database URL normalization, Tortoise setup, and shard-status persistence.

### `def _database_url(url: str) -> str`

**Scope:** `src/database.py` · `module`

[Source](../src/database.py#L36)

Resolve relative SQLite paths against the repository root.

### `def _tortoise_config(config: Settings) -> dict[str, object]`

**Scope:** `src/database.py` · `module`

[Source](../src/database.py#L48)

Build the ORM configuration for the supplied application settings.

### `def _run_tortoise(command: str) -> int`

**Scope:** `src/database.py` · `module`

[Source](../src/database.py#L67)

Forward command options and exit status to the Tortoise CLI.

### `def makemigrations() -> int`

**Scope:** `src/database.py` · `module`

[Source](../src/database.py#L75)

Generate migrations from changes to the BotFragg models.

### `def migrate() -> int`

**Scope:** `src/database.py` · `module`

[Source](../src/database.py#L80)

Apply pending migrations to the configured BotFragg database.

### `def rollback() -> None`

**Scope:** `src/database.py` · `module`

[Source](../src/database.py#L85)

Undo only the last migration applied to the configured database.

### `async def rollback_latest(executor: MigrationExecutor, *, dry_run: bool) -> None`

**Scope:** `src/database.py` · `module`

[Source](../src/database.py#L105)

Verify the plan goes back exactly one step before changing the schema.

### `async def connect_database(config: Settings, *, generate_schemas: bool = False) -> None`

**Scope:** `src/database.py` · `module`

[Source](../src/database.py#L130)

Initialize Tortoise and optionally create missing development schemas.

### `async def ping_database() -> None`

**Scope:** `src/database.py` · `module`

[Source](../src/database.py#L137)

Run a minimal query against the default database connection.

### `async def close_database() -> None`

**Scope:** `src/database.py` · `module`

[Source](../src/database.py#L142)

Close all Tortoise database connections.

### `async def get_shard_status_message_id(channel_id: int) -> int | None`

**Scope:** `src/database.py` · `module`

[Source](../src/database.py#L147)

Return the saved status-message ID for a channel, if one exists.

### `async def save_shard_status_message(channel_id: int, message_id: int) -> None`

**Scope:** `src/database.py` · `module`

[Source](../src/database.py#L153)

Create or update the status-message reference for a channel.

## `src/health.py`

Background-job evidence and a local, credential-free container health check.

### `class JobHealth`

**Scope:** `src/health.py` · `module`

[Source](../src/health.py#L23)

Track actual completion, failures, and elapsed time for one scheduled job.

### `def failure(self, name: str) -> None`

**Scope:** `src/health.py` · `JobHealth`

[Source](../src/health.py#L33)

Record a failure, including one handled inside a job's retry logic.

### `def track(self, name: str) -> Generator[None]`

**Scope:** `src/health.py` · `JobHealth`

[Source](../src/health.py#L41)

Measure one attempt; exceptions and cancellation never count as success.

### `def snapshot(self, *, running: bool, failed: bool, now: float) -> dict[str, object]`

**Scope:** `src/health.py` · `JobHealth`

[Source](../src/health.py#L60)

Report stopped, failed, or overdue work without exposing user data.

### `def write_health(snapshot: dict[str, object], path: Path = HEALTH_PATH) -> None`

**Scope:** `src/health.py` · `module`

[Source](../src/health.py#L85)

Replace the status file atomically so probes never read partial JSON.

### `def healthcheck(path: Path = HEALTH_PATH) -> bool`

**Scope:** `src/health.py` · `module`

[Source](../src/health.py#L99)

Require a fresh successful heartbeat; malformed or missing files fail closed.

## `src/localization.py`

Fluent catalogs for Discord command metadata and BotFragg messages.

### `class _FluentFileLoader(AbstractResourceLoader)`

**Scope:** `src/localization.py` · `module`

[Source](../src/localization.py#L23)

Read Fluent resources without fluent.runtime's deprecated codec loader.

### `def __init__(self, root: Path) -> None`

**Scope:** `src/localization.py` · `_FluentFileLoader`

[Source](../src/localization.py#L29)

Store the directory containing one subdirectory per locale.

### `def resources(self, locale: str, resource_ids: list[str]) -> Generator[list[Resource]]`

**Scope:** `src/localization.py` · `_FluentFileLoader`

[Source](../src/localization.py#L33)

Yield parsed resources for one locale, skipping missing files.

### `class BotFraggTranslator(app_commands.Translator)`

**Scope:** `src/localization.py` · `module`

[Source](../src/localization.py#L46)

Translate Discord command metadata and runtime messages from Fluent files.

### `def __init__(self, locales_dir: Path = LOCALES_DIR) -> None`

**Scope:** `src/localization.py` · `BotFraggTranslator`

[Source](../src/localization.py#L49)

Load catalog files lazily and keep one fallback bundle per locale.

### `def _catalog(self, locale: str) -> FluentLocalization`

**Scope:** `src/localization.py` · `BotFraggTranslator`

[Source](../src/localization.py#L54)

Create and cache a locale bundle with English as a fallback.

### `def text(self, locale: discord.Locale | str | None, key: str, **arguments: object) -> str`

**Scope:** `src/localization.py` · `BotFraggTranslator`

[Source](../src/localization.py#L65)

Format a message, falling back to the English catalog when needed.

### `async def translate(self, string: app_commands.locale_str, locale: discord.Locale, context: app_commands.TranslationContext) -> str | None`

**Scope:** `src/localization.py` · `BotFraggTranslator`

[Source](../src/localization.py#L89)

Return a translated command string or defer to Discord's English source.

## `src/main.py`

Executable entry point that configures logging and starts BotFragg.

### `def main() -> None`

**Scope:** `src/main.py` · `module`

[Source](../src/main.py#L10)

Load settings, configure logging, and run the Discord client.

## `src/migrations/0001_initial.py`

Create the initial user, account, and alert tables.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0001_initial.py` · `module`

[Source](../src/migrations/0001_initial.py#L8)

Define the initial persisted BotFragg schema and ownership relations.

## `src/migrations/0002_add_command_analytics.py`

Add persistent command invocation analytics.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0002_add_command_analytics.py` · `module`

[Source](../src/migrations/0002_add_command_analytics.py#L7)

Add the nullable Discord scope fields used by command statistics.

## `src/migrations/0003_add_suggestions.py`

Add the suggestion and suggestion-follower tables.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0003_add_suggestions.py` · `module`

[Source](../src/migrations/0003_add_suggestions.py#L8)

Create suggestion records and their unique follower relationship.

## `src/migrations/0004_add_shard_status_message.py`

Add storage for reusing the shard-status message in each channel.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0004_add_shard_status_message.py` · `module`

[Source](../src/migrations/0004_add_shard_status_message.py#L7)

Create the channel-to-status-message mapping table.

## `src/migrations/0005_shop_sharing_opt_in.py`

Make cross-user shop viewing opt-in and reset existing users to private.

### `async def _reset_shop_sharing(apps, schema_editor) -> None`

**Scope:** `src/migrations/0005_shop_sharing_opt_in.py` · `module`

[Source](../src/migrations/0005_shop_sharing_opt_in.py#L7)

Reset stored rows, which kept the old shared-by-default value.

### `async def _restore_shop_sharing(apps, schema_editor) -> None`

**Scope:** `src/migrations/0005_shop_sharing_opt_in.py` · `module`

[Source](../src/migrations/0005_shop_sharing_opt_in.py#L13)

Leave stored choices alone; only the schema default reverts on rollback.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0005_shop_sharing_opt_in.py` · `module`

[Source](../src/migrations/0005_shop_sharing_opt_in.py#L17)

Require users to opt in before others can view their shop.

## `src/migrations/0006_index_owners_and_widen_analytics.py`

Index account ownership columns and widen analytics ids.

### `async def _create_account_index(apps, schema_editor) -> None`

**Scope:** `src/migrations/0006_index_owners_and_widen_analytics.py` · `module`

[Source](../src/migrations/0006_index_owners_and_widen_analytics.py#L9)

Create the owner index unless a development schema already made it.

### `async def _drop_account_index(apps, schema_editor) -> None`

**Scope:** `src/migrations/0006_index_owners_and_widen_analytics.py` · `module`

[Source](../src/migrations/0006_index_owners_and_widen_analytics.py#L19)

Remove the owner index, tolerating a schema that never had it.

### `async def _widen_sequence(apps, schema_editor) -> None`

**Scope:** `src/migrations/0006_index_owners_and_widen_analytics.py` · `module`

[Source](../src/migrations/0006_index_owners_and_widen_analytics.py#L30)

Widen the analytics id sequence, which ALTER COLUMN does not touch.

### `async def _guard_rollback(_apps, schema_editor) -> None`

**Scope:** `src/migrations/0006_index_owners_and_widen_analytics.py` · `module`

[Source](../src/migrations/0006_index_owners_and_widen_analytics.py#L37)

Refuse a rollback that would put ids or the sequence back over 32 bits.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0006_index_owners_and_widen_analytics.py` · `module`

[Source](../src/migrations/0006_index_owners_and_widen_analytics.py#L52)

Speed up per-owner lookups and stop analytics ids overflowing at 2^31.

## `src/migrations/0007_record_model_options.py`

Record model options that earlier migrations never wrote to migration state.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0007_record_model_options.py` · `module`

[Source](../src/migrations/0007_record_model_options.py#L8)

Keep future makemigrations diffs limited to real schema changes.

## `src/migrations/0008_add_profile_sharing.py`

Add opt-in profile sharing for /profile.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0008_add_profile_sharing.py` · `module`

[Source](../src/migrations/0008_add_profile_sharing.py#L7)

Let users opt in before others can view their profile.

## `src/migrations/0009_remove_suggestions.py`

Remove the suggestion and suggestion-follower tables.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0009_remove_suggestions.py` · `module`

[Source](../src/migrations/0009_remove_suggestions.py#L7)

Drop suggestion records now that suggestions are handled in Discord forums.

## `src/migrations/0010_index_analytics_created_at.py`

Index command analytics creation time for retention.

### `async def _create_index(apps, schema_editor) -> None`

**Scope:** `src/migrations/0010_index_analytics_created_at.py` · `module`

[Source](../src/migrations/0010_index_analytics_created_at.py#L9)

Create the retention index unless a development schema already made it.

### `async def _drop_index(apps, schema_editor) -> None`

**Scope:** `src/migrations/0010_index_analytics_created_at.py` · `module`

[Source](../src/migrations/0010_index_analytics_created_at.py#L19)

Remove the retention index, tolerating a schema that never had it.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0010_index_analytics_created_at.py` · `module`

[Source](../src/migrations/0010_index_analytics_created_at.py#L30)

Speed up deletion of analytics older than the retention window.

## `src/migrations/0011_add_alert_notifications.py`

Track alert notifications and the Night Market alert preference.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0011_add_alert_notifications.py` · `module`

[Source](../src/migrations/0011_add_alert_notifications.py#L8)

Add per-account notification markers and the Night Market toggle.

## `src/migrations/0012_add_dev_notices.py`

Create persistent development maintenance and announcement notices.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0012_add_dev_notices.py` · `module`

[Source](../src/migrations/0012_add_dev_notices.py#L8)

Create the maintenance and announcement notice tables.

## `src/migrations/0013_add_user_locale.py`

Store each user's Discord locale for localized background messages.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0013_add_user_locale.py` · `module`

[Source](../src/migrations/0013_add_user_locale.py#L7)

Add the user locale column with an English backfill.

## `src/migrations/0014_add_moderation.py`

Create retained moderation state and its append-only audit history.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0014_add_moderation.py` · `module`

[Source](../src/migrations/0014_add_moderation.py#L8)

Create the moderation target and moderation event tables.

## `src/migrations/0015_add_moderation_patterns.py`

Add owner-managed custom regex ban rules.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0015_add_moderation_patterns.py` · `module`

[Source](../src/migrations/0015_add_moderation_patterns.py#L7)

Create the moderation pattern table.

## `src/migrations/0016_add_shop_stats.py`

Add deduplicated storefront observations and learned skin prices.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0016_add_shop_stats.py` · `module`

[Source](../src/migrations/0016_add_shop_stats.py#L8)

Create the storefront observation and skin price tables.

## `src/migrations/0017_generalize_item_prices.py`

Generalize learned skin prices to all observed storefront items.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0017_generalize_item_prices.py` · `module`

[Source](../src/migrations/0017_generalize_item_prices.py#L7)

Rename the price table and add an item type to support bundle items.

## `src/migrations/0018_add_expiry_notice_sent.py`

Remember delivered Riot session expiry notices across daily runs.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0018_add_expiry_notice_sent.py` · `module`

[Source](../src/migrations/0018_add_expiry_notice_sent.py#L7)

Start existing accounts with no recorded expiry notice.

## `src/migrations/0019_add_alert_all_accounts.py`

Make creating skin alerts for every linked Riot account opt-in.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0019_add_alert_all_accounts.py` · `module`

[Source](../src/migrations/0019_add_alert_all_accounts.py#L7)

Keep the selected-account default for new and existing users.

## `src/migrations/0020_sync_model_options.py`

Sync migration state with the existing analytics index and item price model.

### `class Migration(migrations.Migration)`

**Scope:** `src/migrations/0020_sync_model_options.py` · `module`

[Source](../src/migrations/0020_sync_model_options.py#L8)

Record model metadata without changing tables or recreating indexes.

## `src/migrations/__init__.py`

Tortoise migration package for the BotFragg database schema.

## `src/models/__init__.py`

Public model exports for application services and Discord cogs.

## `src/models/entities.py`

Tortoise ORM entities and database constraints for BotFragg data.

### `class User(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L11)

Store Discord preferences and the selected linked VALORANT account.

### `class Account(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L31)

Store a user's Riot identity and encrypted authentication payload.

### `def persisted_row(self) -> QuerySet[Account]`

**Scope:** `src/models/entities.py` · `Account`

[Source](../src/models/entities.py#L34)

Scope access to this account's original owner and creation time.

### `class Meta(Model.Meta)`

**Scope:** `src/models/entities.py` · `Account`

[Source](../src/models/entities.py#L55)

Index the owner column used by every account lookup.

### `class Alert(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L61)

Store a skin alert belonging to one linked Riot account.

### `def persisted_row(self) -> QuerySet[Alert]`

**Scope:** `src/models/entities.py` · `Alert`

[Source](../src/models/entities.py#L64)

Scope access to this alert and its account's original identity.

### `class Meta(Model.Meta)`

**Scope:** `src/models/entities.py` · `Alert`

[Source](../src/models/entities.py#L81)

Prevent duplicate alerts for the same account and skin.

### `class AlertNotification(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L87)

Record the live offer window an account was already alerted about.

Keyed by account and skin rather than by alert so removing and re-adding an
alert within the same offer window does not repeat the notification.

### `class Meta(Model.Meta)`

**Scope:** `src/models/entities.py` · `AlertNotification`

[Source](../src/models/entities.py#L101)

Keep one live offer marker per account and skin.

### `class CommandInvocation(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L107)

Store a completed command and its optional guild and channel context.

### `class Meta(Model.Meta)`

**Scope:** `src/models/entities.py` · `CommandInvocation`

[Source](../src/models/entities.py#L118)

Index creation time so retention can prune old analytics efficiently.

### `class ShardStatusMessage(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L124)

Map each configured Discord channel to its persistent status message.

### `class DevMaintenance(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L131)

Store the singleton maintenance mode and its operator audit details.

### `class DevAnnouncement(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L141)

Retain an operator-published announcement for private delivery.

### `class DevAnnouncementRead(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L150)

Record that a Discord user has read a specific announcement.

### `class Meta(Model.Meta)`

**Scope:** `src/models/entities.py` · `DevAnnouncementRead`

[Source](../src/models/entities.py#L158)

Allow one read marker per user and announcement with indexed lookups.

### `class ModerationTarget(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L165)

Store the current ban state for one Discord user or server.

### `class Meta(Model.Meta)`

**Scope:** `src/models/entities.py` · `ModerationTarget`

[Source](../src/models/entities.py#L177)

Keep one state row per target.

### `class ModerationEvent(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L183)

Retain an append-only ban or unban audit entry.

### `class Meta(Model.Meta)`

**Scope:** `src/models/entities.py` · `ModerationEvent`

[Source](../src/models/entities.py#L194)

Index the target and time used by history lookups.

### `class ModerationPattern(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L200)

Store an owner-managed custom regex rule that bans linked users.

### `class ShopOfferObservation(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L212)

Store one deduplicated storefront offer observation for public insights.

### `class Meta(Model.Meta)`

**Scope:** `src/models/entities.py` · `ShopOfferObservation`

[Source](../src/models/entities.py#L228)

Deduplicate offers per shop window and index time-based queries.

### `class ItemPrice(Model)`

**Scope:** `src/models/entities.py` · `module`

[Source](../src/models/entities.py#L237)

Store the latest standard VP price observed for a skin or bundle item.

## `src/monitoring.py`

Plain-text log formatting and privacy filters for console and Discord logs.

### `def _scrub(value: str) -> str`

**Scope:** `src/monitoring.py` · `module`

[Source](../src/monitoring.py#L55)

Filter credentials and secret tokens from operational log text.

### `def _log_text(value: object | None) -> str`

**Scope:** `src/monitoring.py` · `module`

[Source](../src/monitoring.py#L62)

Normalize one log value without newlines or excess length.

### `def _named(obj: object | None, *attrs: str) -> str`

**Scope:** `src/monitoring.py` · `module`

[Source](../src/monitoring.py#L68)

Return the first truthy attribute of obj, normalized for logs.

### `def user_label(user: object | None) -> str`

**Scope:** `src/monitoring.py` · `module`

[Source](../src/monitoring.py#L77)

Return a Discord user's display name and ID for operational logs.

### `def guild_label(guild: object | None) -> str`

**Scope:** `src/monitoring.py` · `module`

[Source](../src/monitoring.py#L87)

Return a Discord guild's name and ID for operational logs.

### `def location_label(interaction: object) -> str`

**Scope:** `src/monitoring.py` · `module`

[Source](../src/monitoring.py#L94)

Return the interaction's guild and channel names and IDs.

### `def account_label(username: object | None, puuid: object | None) -> str`

**Scope:** `src/monitoring.py` · `module`

[Source](../src/monitoring.py#L110)

Return a Riot account's username and PUUID for operational logs.

### `class PlainFormatter(logging.Formatter)`

**Scope:** `src/monitoring.py` · `module`

[Source](../src/monitoring.py#L115)

Render scrubbed logs in the discord.http style with optional ANSI colors.

### `def __init__(self, *, color: bool = False, hide_info_level: bool = False) -> None`

**Scope:** `src/monitoring.py` · `PlainFormatter`

[Source](../src/monitoring.py#L118)

Choose ANSI colors for console output or omit INFO labels in channels.

### `def format(self, record: logging.LogRecord) -> str`

**Scope:** `src/monitoring.py` · `PlainFormatter`

[Source](../src/monitoring.py#L124)

Render prefix, timestamp, scrubbed message, and traceback.

### `def configure_logging(level: int = logging.INFO) -> None`

**Scope:** `src/monitoring.py` · `module`

[Source](../src/monitoring.py#L147)

Configure the unified colored console operational logging pipeline.

## `src/services/__init__.py`

Domain and external-service adapters.

## `src/services/accounts.py`

Persistence operations for user preferences, Riot accounts, and account-data deletion.

### `async def get_user(discord_id: int) -> User | None`

**Scope:** `src/services/accounts.py` · `module`

[Source](../src/services/accounts.py#L32)

Return the stored BotFragg user for a Discord ID, if one exists.

### `async def count_registered_users() -> int`

**Scope:** `src/services/accounts.py` · `module`

[Source](../src/services/accounts.py#L37)

Count users with a stored BotFragg profile.

### `async def daily_shop_user_ids() -> set[int]`

**Scope:** `src/services/accounts.py` · `module`

[Source](../src/services/accounts.py#L42)

Return Discord IDs whose saved preference enables daily shop DMs.

### `async def account_for_user(discord_id: int, puuid: str) -> Account | None`

**Scope:** `src/services/accounts.py` · `module`

[Source](../src/services/accounts.py#L52)

Return a Riot account only when it belongs to the requested Discord user.

### `async def update_user_preference(discord_id: int, field: str, enabled: bool) -> bool`

**Scope:** `src/services/accounts.py` · `module`

[Source](../src/services/accounts.py#L57)

Update one allowlisted Boolean preference and refresh the user's timestamp.

### `async def record_user_locale(discord_id: int, locale: str) -> None`

**Scope:** `src/services/accounts.py` · `module`

[Source](../src/services/accounts.py#L67)

Store the caller's Discord locale for background direct messages.

### `async def selected_account(discord_id: int, *, user: User | None = None, accounts: Sequence[Account] | None = None) -> Account | None`

**Scope:** `src/services/accounts.py` · `module`

[Source](../src/services/accounts.py#L76)

Return the active account, choosing the oldest account when none is selected.

A supplied user or account sequence avoids redundant queries; a supplied user
must belong to ``discord_id``. When choosing a default, the database update is
conditional so a concurrent selection is not overwritten.

### `async def list_accounts(discord_id: int) -> list[Account]`

**Scope:** `src/services/accounts.py` · `module`

[Source](../src/services/accounts.py#L146)

Return a user's Riot accounts in creation order.

### `async def resolve_account(discord_id: int, query: str | None, *, accounts: Sequence[Account] | None = None) -> Account | None`

**Scope:** `src/services/accounts.py` · `module`

[Source](../src/services/accounts.py#L151)

Resolve an account by PUUID, case-insensitive name, or one-based position.

### `async def select_account(discord_id: int, account: Account) -> None`

**Scope:** `src/services/accounts.py` · `module`

[Source](../src/services/accounts.py#L178)

Set a user's active account after verifying that the account is theirs.

### `async def delete_user_data(discord_id: int) -> bool`

**Scope:** `src/services/accounts.py` · `module`

[Source](../src/services/accounts.py#L204)

Delete the user's account data, keeping operational analytics.

Riot accounts, alerts, preferences, and announcement read state are removed.
Command analytics and moderation records are operational and audit history,
so they stay until their own retention or operator action removes them.

## `src/services/alerts.py`

Persistence and orchestration for alerts.

### `def _batched(values: list[T]) -> Iterator[list[T]]`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L44)

Split IDs so a single query cannot exceed the bind-argument limit.

### `def _final_price(offer: Offer) -> int`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L50)

Return the price a purchase actually charges.

### `def _alert_offers(storefront: ShopData, *, include_night_market: bool) -> dict[str, Offer]`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L55)

Return the cheapest offer per skin across the daily shop and Night Market.

### `class AlertPage`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L74)

Hold one bounded page of alerts and its normalized pagination metadata.

### `async def create_alert(user_id: int, account: Account, skin_uuid: UUID) -> tuple[Alert, bool]`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L85)

Create an account-scoped skin alert or return the existing duplicate.

### `async def create_skin_alerts(user: User, skin_uuid: UUID, account: str | None) -> list[Alert]`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L105)

Create missing alerts on the requested accounts without switching accounts.

### `async def _alert_boundary_page(user_id: int, anchor_id: int, page_size: int, *, forward: bool, inclusive: bool = False) -> list[Alert]`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L153)

Return the page that starts at, after, or before one alert ID.

### `async def list_alerts_page(user_id: int, page: int, page_size: int, *, anchor_id: int | None = None, forward: bool = True, inclusive: bool = False) -> AlertPage`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L179)

Fetch an owner-scoped alert page, wrapping page indexes and bounding size.

When ``anchor_id`` is given the page is anchored to that alert instead of a row
offset, so an alert removed from another view cannot shift the page and skip a
row. ``forward`` selects the page after or before the anchor; paging past either
end wraps around. ``inclusive`` keeps the anchor itself, which re-renders the
same window after one of its rows is removed.

### `async def remove_alert(user_id: int, alert_id: int) -> Alert | None`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L235)

Delete and return an alert only when it belongs to the requesting user.

### `async def first_alert(user_id: int) -> Alert | None`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L247)

Return a user's first alert with its linked account loaded.

### `async def user_ids_with_alerts() -> set[int]`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L254)

Return distinct Discord IDs that own at least one alert.

### `async def accounts_for_users(user_ids: list[int]) -> list[Account]`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L264)

Return accounts eligible for daily checks in creation order for one user batch.

### `async def account_ids_with_alerts(account_ids: list[str]) -> set[str]`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L273)

Return only the supplied account IDs that currently have alerts.

### `async def matching_alerts_for_skins(account: Account, skin_uuids: list[str]) -> list[Alert]`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L288)

Fetch alerts for live offers this account has not already been told about.

### `async def current_alert_matches(user_id: int, matches: tuple[tuple[Alert, Offer], ...]) -> list[tuple[Alert, Offer]]`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L312)

Recheck ownership, identity and Night Market opt-outs before each DM.

### `async def mark_alerts_notified(user_id: int, matches: list[tuple[Alert, Offer]]) -> None`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L339)

Record one delivered DM atomically, skipping accounts replaced during send.

### `async def retry_lookup(operation: Callable[[], Awaitable[T]]) -> T`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L375)

Retry transient lookups up to three times without replaying deliveries.

Short host cooldowns are waited out; longer ones raise so the run can finish
and report the affected accounts as failures.

### `async def run_daily_alerts(shop: ShopService, *, alert_concurrency: int, delay_between_alerts_seconds: float, dry_run: bool, on_shop: ShopOutcomeHandler, on_credentials_expired: CredentialsExpiredHandler, skip_user: Callable[[int], Awaitable[bool]] | None = None) -> dict[str, int]`

**Scope:** `src/services/alerts.py` · `module`

[Source](../src/services/alerts.py#L396)

Check eligible accounts with bounded concurrency and report run totals.

``dry_run`` performs the lookups without sending notifications. Each user gets
one callback for all matching offers and their optional daily shop. Expired
credentials have a separate callback. Both return delivery failure counts.
Totals distinguish expired credentials, shop and delivery failures;
``failures`` is their sum. ``skip_user`` filters users before account work and
again before each delivery, so a ban during the run stops further Riot work or
DMs.

## `src/services/analytics.py`

Persistence and orchestration for analytics.

### `async def command_analytics(user_id: int) -> AsyncGenerator[asyncio.Event]`

**Scope:** `src/services/analytics.py` · `module`

[Source](../src/services/analytics.py#L28)

Track a command so deletion can cancel its late personal-data writes.

### `async def deleting_analytics(user_id: int) -> AsyncGenerator[None]`

**Scope:** `src/services/analytics.py` · `module`

[Source](../src/services/analytics.py#L44)

Serialize deletion with personal-data writes and cancel active commands.

### `async def personal_data_write(user_id: int) -> AsyncGenerator[bool]`

**Scope:** `src/services/analytics.py` · `module`

[Source](../src/services/analytics.py#L58)

Hold deletion off during a write, rejecting a command cancelled by deletion.

### `async def record_command_invocation(*, command: str, user_id: int, guild_id: int | None, channel_id: int | None, cancelled: asyncio.Event | None = None) -> None`

**Scope:** `src/services/analytics.py` · `module`

[Source](../src/services/analytics.py#L65)

Persist a successful command invocation with its optional Discord scope.

### `async def command_stats(*, user_id: int | None = None, guild_id: int | None = None) -> tuple[int, str | None]`

**Scope:** `src/services/analytics.py` · `module`

[Source](../src/services/analytics.py#L85)

Return a scoped command-use count and the most-used command.

Exactly one of ``user_id`` or ``guild_id`` is required. Ties for the most-used
command are resolved alphabetically for stable results.

### `async def prune_command_analytics(cutoff: datetime, *, batch_size: int = 5000) -> int`

**Scope:** `src/services/analytics.py` · `module`

[Source](../src/services/analytics.py#L114)

Delete old command analytics in bounded batches and return the total.

## `src/services/auth.py`

Riot OAuth callbacks, encrypted credentials, and refreshable auth headers.

### `class TokenData(TypedDict)`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L37)

Riot token fields after trust-boundary validation.

### `class UserInfo(TypedDict)`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L45)

Validated Riot identity fields used to display the linked account name.

### `class LoginCredentials(TypedDict)`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L52)

Credential payload constructed from a validated login response.

### `class AuthResult`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L63)

Represent an authentication outcome and localized failure details.

### `class AuthService`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L72)

Manage Riot login, token refresh, entitlement repair, and account linking.

### `def __init__(self, config: Settings, http: HTTPClient, vault: AuthVault, *, moderation: ModerationService | None = None) -> None`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L75)

Bind settings, the HTTP client, token vault, and moderation service.

### `def _credentials(self, account: Account) -> dict[str, Any]`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L101)

Normalize unreadable credentials without overwriting the stored blob.

### `async def cancel_logins(self, discord_id: int) -> AsyncGenerator[None]`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L109)

Serialize deletion with login commits and discard late tokens after success.

### `async def refresh_version(self) -> str`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L130)

Fetch Riot's current client version and return the catalog version key.

### `def riot_headers(self) -> dict[str, str]`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L151)

Platform and current client-version headers expected by Riot.

### `def login_url(self, discord_id: int) -> str`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L161)

Return a reusable Riot authorization URL while its nonce remains valid.

The nonce lives for ten minutes. Reopening the link within that lifetime
returns the same URL, so the browser flow can be retried without a new
authorization attempt.

### `async def redeem_callback(self, discord_id: int, callback_url: str) -> AuthResult`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L185)

Exchange a callback code, verify its nonce, and securely link the account.

The authorization code is single-use, but the login URL stays valid until
the account is linked or its nonce expires after ten minutes. A failure
after Riot accepts the code therefore keeps the nonce, so the user can
reopen the same link. A Riot account already owned by another Discord user,
or a user at the account limit, is rejected without replacing the existing
owner.

### `async def ensure(self, account: Account, *, force: bool = False) -> AuthResult`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L326)

Serialize credential checks for an account and return its usable auth state.

### `async def _ensure_locked(self, account: Account, *, cancelled: asyncio.Event, force: bool = False) -> AuthResult`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L340)

Check token lifetime and repair or refresh credentials while holding its lock.

### `async def refresh(self, account: Account, *, force: bool = False) -> AuthResult`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L372)

Refresh one account's Riot tokens under its per-account lock.

### `async def _refresh_locked(self, account: Account, *, cancelled: asyncio.Event, force: bool = False) -> AuthResult`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L386)

Refresh tokens with version-checked persistence to protect concurrent updates.

### `async def _save_pending_refresh(self, account: Account) -> Account | None`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L498)

Persist a returned token without repeating its exchange after a DB outage.

### `async def _auth_attempt(self, account: Account, cancelled: asyncio.Event) -> AsyncGenerator[None]`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L518)

Share transient failure cooldowns under the caller's account lock.

### `async def clear_credentials(self, account: Account) -> None`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L549)

Remove the selected account's Riot tokens while coordinating with refreshes.

### `async def _clear_credentials_locked(self, account: Account) -> None`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L562)

Clear credentials only if the stored auth version still matches the caller.

### `async def auth_headers(self, account: Account) -> dict[str, str]`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L570)

Return fresh Riot authorization headers or raise when login is required.

### `async def _repair_entitlement(self, account: Account, auth: Mapping[str, Any], *, cancelled: asyncio.Event, refresh_on_missing: bool = False) -> AuthResult`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L600)

Fetch and persist an entitlement token, optionally refreshing on absence.

### `def prune_expired_nonces(self) -> None`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L645)

Release abandoned login attempts after their ten-minute lifetime.

### `async def _user_info(self, auth: Mapping[str, Any]) -> UserInfo | None`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L654)

Fetch the Riot game name and tag line associated with an access token.

### `async def _entitlement(self, auth: Mapping[str, Any]) -> str | None`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L671)

Request an entitlement token and surface transient Riot failures.

### `async def _region(self, auth: Mapping[str, Any]) -> str | None`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L696)

Resolve the VALORANT shard affinity associated with an ID token.

### `def _user_agent(self) -> str`

**Scope:** `src/services/auth.py` · `AuthService`

[Source](../src/services/auth.py#L718)

Build the Riot authentication user agent from the latest client build.

### `def _token_data(data: dict[str, Any]) -> TokenData`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L728)

Validate token response fields before using or persisting credentials.

### `def decode_jwt(token: str | None) -> dict[str, Any]`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L743)

Decode a JWT payload for claim lookup without performing signature validation.

### `def token_expiry(token: str | None) -> float`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L756)

Return the token's Unix expiry time, or zero when it cannot be decoded.

### `def riot_region(region: str | None) -> str`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L764)

Map missing and LATAM/Brazil affinities to Riot's North America API host.

### `def pd_url(region: str | None, path: str) -> str`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L769)

Build a regional VALORANT player-data URL for one API path.

### `class AuthenticationRequiredError(RuntimeError)`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L774)

Raised when a Riot request cannot proceed without a new user login.

### `def __init__(self, message: str, *, account: Account | None = None) -> None`

**Scope:** `src/services/auth.py` · `AuthenticationRequiredError`

[Source](../src/services/auth.py#L777)

Identify the session Riot rejected, including a failed refresh.

### `def bad_claims(response: HTTPResult) -> bool`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L783)

Return whether Riot rejected the stored entitlement token.

### `async def request_many_with_claims_repair(auth: AuthService, account: Account, headers: dict[str, str], requests: Sequence[Callable[[dict[str, str]], Awaitable[HTTPResult]]]) -> list[HTTPResult]`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L792)

Send authenticated requests together, refreshing once when claims are rejected.

Repairing once for the whole batch avoids rotating the same account's tokens
several times when Riot rejects every concurrent request.

### `async def request_with_claims_repair(auth: AuthService, account: Account, headers: dict[str, str], request: Callable[[dict[str, str]], Awaitable[HTTPResult]]) -> HTTPResult`

**Scope:** `src/services/auth.py` · `module`

[Source](../src/services/auth.py#L821)

Send an authenticated request, refreshing once when Riot rejects its claims.

## `src/services/catalog.py`

VALORANT skin, bundle, accessory, and mission metadata with a local cache.

### `def localized_text(value: Any, locale: object | None = None) -> str`

**Scope:** `src/services/catalog.py` · `module`

[Source](../src/services/catalog.py#L65)

Resolve VALORANT-API text for a Discord locale with English fallback.

### `def _localized_values(value: Any) -> dict[str, str]`

**Scope:** `src/services/catalog.py` · `module`

[Source](../src/services/catalog.py#L84)

Normalize a localized string or locale map into nonempty values.

### `def _combined_names(parent: dict[str, str], act: dict[str, str]) -> dict[str, str]`

**Scope:** `src/services/catalog.py` · `module`

[Source](../src/services/catalog.py#L97)

Join a parent season name and an act name for each localized locale.

### `def _catalog_rows(value: Any, label: str) -> list[dict[str, Any]]`

**Scope:** `src/services/catalog.py` · `module`

[Source](../src/services/catalog.py#L114)

Validate upstream rows and the identifiers/media consumed by catalog views.

### `class Skin`

**Scope:** `src/services/catalog.py` · `module`

[Source](../src/services/catalog.py#L141)

Hold normalized skin identity, display data, pricing, levels, and chromas.

### `def name_for(self, locale: object | None = None) -> str`

**Scope:** `src/services/catalog.py` · `Skin`

[Source](../src/services/catalog.py#L154)

Return this skin's localized or English name, or empty when missing.

### `def chroma_label(self, chroma_uuid: str | None, locale: object | None = None) -> str | None`

**Scope:** `src/services/catalog.py` · `Skin`

[Source](../src/services/catalog.py#L160)

Return the equipped variant's localized label, when it has one.

### `class Weapon`

**Scope:** `src/services/catalog.py` · `module`

[Source](../src/services/catalog.py#L189)

Hold normalized identity and display data for one weapon.

### `def name_for(self, locale: object | None = None) -> str`

**Scope:** `src/services/catalog.py` · `Weapon`

[Source](../src/services/catalog.py#L199)

Return this weapon's localized or English name, or empty when missing.

### `class Bundle`

**Scope:** `src/services/catalog.py` · `module`

[Source](../src/services/catalog.py#L207)

Hold static display metadata for a VALORANT bundle.

### `def name_for(self, locale: object | None = None) -> str`

**Scope:** `src/services/catalog.py` · `Bundle`

[Source](../src/services/catalog.py#L219)

Return this bundle's localized or English name, or empty when missing.

### `def subtitle_for(self, locale: object | None = None) -> str | None`

**Scope:** `src/services/catalog.py` · `Bundle`

[Source](../src/services/catalog.py#L225)

Return this bundle's localized subtitle, if available.

### `def description_for(self, locale: object | None = None) -> str | None`

**Scope:** `src/services/catalog.py` · `Bundle`

[Source](../src/services/catalog.py#L229)

Return this bundle's localized description, if available.

### `class Accessory`

**Scope:** `src/services/catalog.py` · `module`

[Source](../src/services/catalog.py#L238)

Hold normalized display data for a non-skin cosmetic reward.

### `def name_for(self, locale: object | None = None) -> str`

**Scope:** `src/services/catalog.py` · `Accessory`

[Source](../src/services/catalog.py#L249)

Return this accessory's localized name, or empty when metadata is missing.

### `def title_text_for(self, locale: object | None = None) -> str | None`

**Scope:** `src/services/catalog.py` · `Accessory`

[Source](../src/services/catalog.py#L253)

Return localized accessory title text, if available.

### `def _invalid_snapshot_rows(rows: list[Any], identifiers: tuple[str, ...]) -> bool`

**Scope:** `src/services/catalog.py` · `module`

[Source](../src/services/catalog.py#L261)

Return whether any cached catalog row is structurally unusable.

### `def _skin_from_snapshot(item: dict[str, Any]) -> Skin`

**Scope:** `src/services/catalog.py` · `module`

[Source](../src/services/catalog.py#L293)

Build a skin from a cached row, tolerating legacy single-name rows.

### `def _bundle_from_snapshot(item: dict[str, Any]) -> Bundle`

**Scope:** `src/services/catalog.py` · `module`

[Source](../src/services/catalog.py#L311)

Build a bundle from a cached row, tolerating legacy single-name rows.

### `def _weapon_from_snapshot(item: dict[str, Any]) -> Weapon`

**Scope:** `src/services/catalog.py` · `module`

[Source](../src/services/catalog.py#L336)

Build a weapon from a cached row, tolerating legacy single-name rows.

### `class CatalogService`

**Scope:** `src/services/catalog.py` · `module`

[Source](../src/services/catalog.py#L353)

Load, refresh, search, and cache VALORANT catalog data.

### `def __init__(self, http: HTTPClient) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L356)

Prepare in-memory indexes and the repository catalog snapshot.

### `async def load(self) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L394)

Load the saved catalog off the event loop or fetch a fresh snapshot.

### `async def _fetch_version(self) -> str`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L422)

Return the upstream catalog version used to detect a game patch.

### `async def refresh(self, *, check_version: bool = False, version: str | None = None) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L441)

Fetch the current weapon and bundle catalogs and save their snapshot.

When ``check_version`` is true, skip rebuilding only if the upstream version
and local cache format are current. A saved version change invalidates
accessory metadata, including requests that began before the refresh.
A failed save restores the previous catalog even during cancellation.
``version`` lets a caller reuse a version it already fetched.

### `async def _fetch_data(self, kind: str) -> list[dict[str, Any]]`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L548)

Fetch one catalog endpoint and return its validated data rows.

### `async def mission_metadata(self) -> dict[str, dict[str, Any]]`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L560)

Cache mission definitions for 30 minutes and failed refreshes for 30 seconds.

### `async def _game_document(self, key: str, endpoint: str, *, force: bool = False) -> Any`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L621)

Return one game-metadata document, refetching it when stale or forced.

### `async def _load_game_metadata(self) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L666)

Prefill the game-metadata cache from the saved snapshot.

### `async def _save_game_metadata(self, key: str, data: list[dict[str, Any]], generation: int) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L704)

Persist one game-metadata document unless a patch dropped it meanwhile.

### `def _write_game_metadata(self, payload: str) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L723)

Write the game-metadata snapshot through a temporary file replacement.

### `def _unlink_game_metadata(self) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L730)

Remove the saved game-metadata snapshot when it is no longer valid.

### `async def _drop_game_metadata(self) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L734)

Forget game metadata so a game patch refreshes it on next use.

### `async def refresh_game_metadata(self) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L746)

Refetch every game-metadata document for the version refresh.

### `async def ranks(self) -> dict[int, dict[str, str]]`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L759)

Return competitive tier numbers mapped to their localized names.

### `async def maps(self) -> dict[str, dict[str, str]]`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L786)

Return map asset paths and identifiers mapped to localized names.

### `async def current_act(self) -> tuple[str, dict[str, str]] | None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L803)

Return the running act's identifier and localized names, if known.

### `def _build(self, weapons: list[dict[str, Any]], bundles: list[dict[str, Any]]) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L842)

Normalize weapon and bundle responses and rebuild lookup indexes.

### `def _reindex(self) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L917)

Index skins by their UUID, offer UUID, and level UUID aliases.

### `def get_skin(self, uuid: str) -> Skin | None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L928)

Resolve a skin from any indexed base, offer, or level identifier.

### `def get_weapon(self, uuid: str) -> Weapon | None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L932)

Resolve a weapon by its Riot UUID.

### `def get_bundle(self, uuid: str) -> Bundle | None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L936)

Resolve bundle metadata by its Riot UUID.

### `async def accessory(self, item_type: str, uuid: str) -> Accessory | None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L941)

Fetch and cache a supported accessory using its Riot item type ID.

### `async def _buddy_accessory(self, uuid: str) -> Accessory | None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L994)

Resolve a Riot bundle buddy by its buddy or level UUID.

### `def _accessory_from_data(endpoint: str, raw: dict[str, Any]) -> Accessory`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L1066)

Convert endpoint-specific Riot accessory data into a common display shape.

### `def search_skins(self, query: str, *, locale: object | None = None, limit: int = 25, min_score: int = 35) -> list[Skin]`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L1093)

Search localized names first, retaining English-name fallback matches.

Names are compared case-insensitively; ``min_score`` is the lowest
fuzzy-match score accepted, and an exactly matching name scores 100.

### `def update_prices(self, prices: dict[str, int]) -> bool`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L1128)

Apply observed prices to all catalog items and return whether any changed.

### `def get_price(self, item_uuid: str) -> int | None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L1156)

Return the latest observed price for any catalog item UUID.

### `async def save_snapshot(self) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L1160)

Persist the loaded catalog with its current metadata and item prices.

### `def _serialize(self) -> str`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L1168)

Encode the version, prices, skins, bundles, and weapons as compact JSON.

### `def _save(self, snapshot: str) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L1180)

Write a complete catalog snapshot through a temporary file replacement.

### `def _deserialize(self, raw: dict[str, Any]) -> None`

**Scope:** `src/services/catalog.py` · `CatalogService`

[Source](../src/services/catalog.py#L1187)

Restore catalog records and prices from a snapshot and rebuild indexes.

## `src/services/crosshair.py`

Fetch, decode, and encode a user's VALORANT crosshair profiles.

### `class CrosshairUnavailableError(RuntimeError)`

**Scope:** `src/services/crosshair.py` · `module`

[Source](../src/services/crosshair.py#L50)

Raised when Riot's crosshair settings cannot be loaded or decoded.

### `class CrosshairProfile`

**Scope:** `src/services/crosshair.py` · `module`

[Source](../src/services/crosshair.py#L55)

One crosshair profile and its import/export code.

### `class _CacheEntry`

**Scope:** `src/services/crosshair.py` · `module`

[Source](../src/services/crosshair.py#L65)

Cached profiles tied to one account identity.

### `def _hex(color: Mapping[str, Any], *, alpha: bool = False) -> str`

**Scope:** `src/services/crosshair.py` · `module`

[Source](../src/services/crosshair.py#L73)

Format one RGBA colour mapping as an uppercase hex string.

### `def _fmt(value: Any) -> str`

**Scope:** `src/services/crosshair.py` · `module`

[Source](../src/services/crosshair.py#L79)

Format a setting the same way the game writes it into a share code.

### `class _Encoder`

**Scope:** `src/services/crosshair.py` · `module`

[Source](../src/services/crosshair.py#L91)

Collect code tokens and warnings for one crosshair section.

### `def __init__(self) -> None`

**Scope:** `src/services/crosshair.py` · `_Encoder`

[Source](../src/services/crosshair.py#L94)

Start an empty token list.

### `def put(self, key: str, value: object, default: object) -> None`

**Scope:** `src/services/crosshair.py` · `_Encoder`

[Source](../src/services/crosshair.py#L99)

Emit ``key;value`` unless it equals the game's default.

### `def _color(encoder: _Encoder, color: Mapping[str, Any], custom: Mapping[str, Any], use_custom: bool, default_index: int) -> None`

**Scope:** `src/services/crosshair.py` · `module`

[Source](../src/services/crosshair.py#L109)

Encode the colour index and custom colour of one crosshair section.

### `def _lines(encoder: _Encoder, group: Mapping[str, Any], prefix: str, defaults: Mapping[str, object]) -> None`

**Scope:** `src/services/crosshair.py` · `module`

[Source](../src/services/crosshair.py#L130)

Encode one set of inner or outer lines.

### `def _crosshair(profile: Mapping[str, Any]) -> _Encoder`

**Scope:** `src/services/crosshair.py` · `module`

[Source](../src/services/crosshair.py#L163)

Encode one primary, ADS, or focus-mode crosshair section.

### `def profile_to_code(profile: Mapping[str, Any]) -> tuple[str, list[str]]`

**Scope:** `src/services/crosshair.py` · `module`

[Source](../src/services/crosshair.py#L192)

Encode one saved crosshair profile into a VALORANT share code.

### `def decode_settings(body: Any) -> dict[str, Any]`

**Scope:** `src/services/crosshair.py` · `module`

[Source](../src/services/crosshair.py#L234)

Decode Riot's base64 and zlib player-preferences payload into JSON.

### `def profiles_from_settings(settings: Mapping[str, Any]) -> list[CrosshairProfile]`

**Scope:** `src/services/crosshair.py` · `module`

[Source](../src/services/crosshair.py#L262)

Extract and encode every saved crosshair profile.

### `class CrosshairService`

**Scope:** `src/services/crosshair.py` · `module`

[Source](../src/services/crosshair.py#L322)

Fetch crosshair profiles from Riot and encode them for the command.

### `def __init__(self, auth: AuthService, http: HTTPClient, *, ttl: float = CACHE_TTL_SECONDS) -> None`

**Scope:** `src/services/crosshair.py` · `CrosshairService`

[Source](../src/services/crosshair.py#L325)

Bind the authentication and HTTP services and start an empty cache.

### `async def profiles(self, account: Account, *, refresh: bool = False) -> list[CrosshairProfile]`

**Scope:** `src/services/crosshair.py` · `CrosshairService`

[Source](../src/services/crosshair.py#L339)

Return encoded profiles, reusing or refreshing the account's cache.

### `def render_png(self, profile: CrosshairProfile) -> bytes`

**Scope:** `src/services/crosshair.py` · `CrosshairService`

[Source](../src/services/crosshair.py#L371)

Render one encoded profile to PNG bytes.

### `def invalidate(self, puuid: str) -> None`

**Scope:** `src/services/crosshair.py` · `CrosshairService`

[Source](../src/services/crosshair.py#L375)

Drop a cached account after logout or credential changes.

### `def _prune(self, now: float) -> None`

**Scope:** `src/services/crosshair.py` · `CrosshairService`

[Source](../src/services/crosshair.py#L379)

Drop expired entries and bound the cache size.

## `src/services/crosshair_render.py`

Render a VALORANT crosshair share code to a PNG without network access.

### `class CrosshairCodeError(ValueError)`

**Scope:** `src/services/crosshair_render.py` · `module`

[Source](../src/services/crosshair_render.py#L30)

Raised when a share code cannot be parsed or drawn.

### `def parse_code(code: str) -> dict[str, str]`

**Scope:** `src/services/crosshair_render.py` · `module`

[Source](../src/services/crosshair_render.py#L34)

Parse a share code and return the primary (``P``) section's settings.

### `def _number(settings: dict[str, str], key: str, default: float, maximum: float, *, minimum: float = 0.0) -> float`

**Scope:** `src/services/crosshair_render.py` · `module`

[Source](../src/services/crosshair_render.py#L66)

Read one finite, in-range setting value.

### `def _integer(settings: dict[str, str], key: str, default: float, maximum: float) -> int`

**Scope:** `src/services/crosshair_render.py` · `module`

[Source](../src/services/crosshair_render.py#L84)

Read one setting that the game stores as a whole number.

### `def _composite(image: Image.Image, box: tuple[int, int, int, int], fill: tuple[int, int, int, int]) -> Image.Image`

**Scope:** `src/services/crosshair_render.py` · `module`

[Source](../src/services/crosshair_render.py#L92)

Draw one rectangle on its own layer and composite it onto the canvas.

### `def render_crosshair(code: str, *, transparent: bool = True) -> Image.Image`

**Scope:** `src/services/crosshair_render.py` · `module`

[Source](../src/services/crosshair_render.py#L101)

Render the primary crosshair of a share code to a 256x256 image.

### `def render_png(code: str, *, transparent: bool = True, scale: int = 2) -> bytes`

**Scope:** `src/services/crosshair_render.py` · `module`

[Source](../src/services/crosshair_render.py#L178)

Render a share code to PNG bytes, optionally upscaled 1-4 times.

## `src/services/crypto.py`

Authenticated encryption for persisted Riot credential payloads.

### `class AuthVault`

**Scope:** `src/services/crypto.py` · `module`

[Source](../src/services/crypto.py#L12)

Encrypt and decrypt credential mappings with the configured Fernet key.

### `def __init__(self, key: str) -> None`

**Scope:** `src/services/crypto.py` · `AuthVault`

[Source](../src/services/crypto.py#L15)

Validate the encryption key and prepare the Fernet cipher.

### `def encrypt(self, auth: Mapping[str, Any]) -> str`

**Scope:** `src/services/crypto.py` · `AuthVault`

[Source](../src/services/crypto.py#L24)

Serialize and authenticate a credential mapping as a Fernet token.

### `def decrypt(self, token: str | None) -> dict[str, Any]`

**Scope:** `src/services/crypto.py` · `AuthVault`

[Source](../src/services/crypto.py#L29)

Decode a stored token, returning an empty mapping when it is absent.

## `src/services/dev_notices.py`

Persisted dev maintenance state and announcement delivery helpers.

### `def _read_action(interaction: discord.Interaction[Any]) -> bool`

**Scope:** `src/services/dev_notices.py` · `module`

[Source](../src/services/dev_notices.py#L28)

Return whether an interaction came from the Mark read button.

### `def _self_service(interaction: discord.Interaction[Any]) -> bool`

**Scope:** `src/services/dev_notices.py` · `module`

[Source](../src/services/dev_notices.py#L35)

Return whether a banned user may still manage their own account data.

### `class DevNotices`

**Scope:** `src/services/dev_notices.py` · `module`

[Source](../src/services/dev_notices.py#L46)

Cache dev notices and gate or deliver them around interactions.

### `def __init__(self, bot: BotFraggBot) -> None`

**Scope:** `src/services/dev_notices.py` · `DevNotices`

[Source](../src/services/dev_notices.py#L49)

Bind the owning bot and start with maintenance disabled.

### `async def load(self) -> None`

**Scope:** `src/services/dev_notices.py` · `DevNotices`

[Source](../src/services/dev_notices.py#L56)

Load persisted state, failing open when it cannot be read.

### `async def set_maintenance(self, *, enabled: bool, reason: str | None, updated_by: int) -> None`

**Scope:** `src/services/dev_notices.py` · `DevNotices`

[Source](../src/services/dev_notices.py#L71)

Persist maintenance mode, clearing the reason when it is disabled.

### `async def publish(self, message: str, *, created_by: int) -> DevAnnouncement`

**Scope:** `src/services/dev_notices.py` · `DevNotices`

[Source](../src/services/dev_notices.py#L87)

Persist an announcement and make it the newest one.

### `async def pending_announcement(self, user_id: int) -> DevAnnouncement | None`

**Scope:** `src/services/dev_notices.py` · `DevNotices`

[Source](../src/services/dev_notices.py#L95)

Return the newest announcement unless this user has already read it.

### `async def mark_read(self, user_id: int, announcement_id: int) -> None`

**Scope:** `src/services/dev_notices.py` · `DevNotices`

[Source](../src/services/dev_notices.py#L111)

Record that a user read an announcement, ignoring repeated marks.

### `def maintenance_embed(self, locale: discord.Locale | str | None) -> discord.Embed`

**Scope:** `src/services/dev_notices.py` · `DevNotices`

[Source](../src/services/dev_notices.py#L127)

Build the private embed shown while maintenance blocks an interaction.

### `def _support_embed(self, locale: discord.Locale | str | None, key: str, colour: int) -> discord.Embed`

**Scope:** `src/services/dev_notices.py` · `DevNotices`

[Source](../src/services/dev_notices.py#L143)

Build a moderation notice.

### `def banned_embed(self, locale: discord.Locale | str | None) -> discord.Embed`

**Scope:** `src/services/dev_notices.py` · `DevNotices`

[Source](../src/services/dev_notices.py#L150)

Build the private embed shown when a moderation ban blocks an interaction.

### `def unbanned_embed(self, locale: discord.Locale | str | None) -> discord.Embed`

**Scope:** `src/services/dev_notices.py` · `DevNotices`

[Source](../src/services/dev_notices.py#L154)

Build the embed telling a user that their ban has been lifted.

### `def support_view(self, locale: discord.Locale | str | None) -> discord.ui.View | None`

**Scope:** `src/services/dev_notices.py` · `DevNotices`

[Source](../src/services/dev_notices.py#L158)

Build the support-server link button shown with moderation notices.

### `async def allow(self, interaction: discord.Interaction[Any]) -> bool`

**Scope:** `src/services/dev_notices.py` · `DevNotices`

[Source](../src/services/dev_notices.py#L173)

Allow an interaction unless a ban or maintenance blocks it.

The ban check fails closed; maintenance keeps its existing fail-open behavior.

### `async def deliver(self, interaction: discord.Interaction[Any]) -> None`

**Scope:** `src/services/dev_notices.py` · `DevNotices`

[Source](../src/services/dev_notices.py#L221)

Send the newest unread announcement privately, swallowing errors.

## `src/services/emojis.py`

Cache Discord application emojis and create them from bundled image assets.

### `class ApplicationEmojiService`

**Scope:** `src/services/emojis.py` · `module`

[Source](../src/services/emojis.py#L89)

Application emoji cache with safe text fallbacks.

### `def __init__(self, client: discord.Client) -> None`

**Scope:** `src/services/emojis.py` · `ApplicationEmojiService`

[Source](../src/services/emojis.py#L92)

Bind the Discord client and initialize the serialized emoji cache.

### `async def warm(self) -> None`

**Scope:** `src/services/emojis.py` · `ApplicationEmojiService`

[Source](../src/services/emojis.py#L102)

Load existing application emojis and create any bundled assets that are missing.

### `async def ensure_profile_emojis(self) -> None`

**Scope:** `src/services/emojis.py` · `ApplicationEmojiService`

[Source](../src/services/emojis.py#L119)

Create the rank, agent, and queue emojis that are still missing.

### `def rank_emoji(self, tier: int | None) -> str`

**Scope:** `src/services/emojis.py` · `ApplicationEmojiService`

[Source](../src/services/emojis.py#L137)

Return the cached application emoji for a competitive tier, if available.

### `def agent_emoji(self, agent_id: str | None) -> str`

**Scope:** `src/services/emojis.py` · `ApplicationEmojiService`

[Source](../src/services/emojis.py#L143)

Return the cached application emoji for one agent, if available.

### `def queue_emoji(self, queue_id: str | None) -> str`

**Scope:** `src/services/emojis.py` · `ApplicationEmojiService`

[Source](../src/services/emojis.py#L151)

Return the cached application emoji for one queue, if available.

### `async def _load(self) -> None`

**Scope:** `src/services/emojis.py` · `ApplicationEmojiService`

[Source](../src/services/emojis.py#L159)

Replace the cache with the application emojis that currently exist.

### `async def _retry_load(self) -> None`

**Scope:** `src/services/emojis.py` · `ApplicationEmojiService`

[Source](../src/services/emojis.py#L166)

Reload after a failed warm, at most once per cooldown window.

### `async def currency(self, kind: str) -> str`

**Scope:** `src/services/emojis.py` · `ApplicationEmojiService`

[Source](../src/services/emojis.py#L179)

Return the emoji for VP, Radianite, or Kingdom Credits, if available.

### `async def battlepass_bars(self) -> tuple[str, str]`

**Scope:** `src/services/emojis.py` · `ApplicationEmojiService`

[Source](../src/services/emojis.py#L184)

Return the filled and empty battlepass progress-bar emoji strings.

### `def skin_emoji(self, tier_uuid: str | None) -> str`

**Scope:** `src/services/emojis.py` · `ApplicationEmojiService`

[Source](../src/services/emojis.py#L191)

Return a cached application emoji for a skin tier, if available.

### `def skin_name(self, name: str, tier_uuid: str | None) -> str`

**Scope:** `src/services/emojis.py` · `ApplicationEmojiService`

[Source](../src/services/emojis.py#L199)

Prefix a skin name with its cached tier emoji when available.

### `async def _get_or_create(self, name: str, source: Path) -> str`

**Scope:** `src/services/emojis.py` · `ApplicationEmojiService`

[Source](../src/services/emojis.py#L204)

Resolve or create one application emoji, returning empty text on failure.

## `src/services/gameplay.py`

Fetch VALORANT progression and matchmaking penalties for linked accounts.

### `class Reward(TypedDict)`

**Scope:** `src/services/gameplay.py` · `module`

[Source](../src/services/gameplay.py#L23)

Validated display data for the next battlepass reward.

### `class BattlepassProgress(TypedDict)`

**Scope:** `src/services/gameplay.py` · `module`

[Source](../src/services/gameplay.py#L33)

The active battlepass and its account-specific progress.

### `class MissionTask(TypedDict)`

**Scope:** `src/services/gameplay.py` · `module`

[Source](../src/services/gameplay.py#L44)

One objective's known progress and target.

### `class MissionProgress(TypedDict)`

**Scope:** `src/services/gameplay.py` · `module`

[Source](../src/services/gameplay.py#L51)

Mission display data, including explicitly unavailable metadata.

### `class Penalty(TypedDict)`

**Scope:** `src/services/gameplay.py` · `module`

[Source](../src/services/gameplay.py#L63)

Normalized penalty data after validating its account identity.

### `class GameplayService`

**Scope:** `src/services/gameplay.py` · `module`

[Source](../src/services/gameplay.py#L75)

Riot gameplay APIs used by battlepass, mission, and penalty commands.

### `def __init__(self, http: HTTPClient, auth: AuthService, catalog: CatalogService) -> None`

**Scope:** `src/services/gameplay.py` · `GameplayService`

[Source](../src/services/gameplay.py#L78)

Bind the shared Riot client, authentication service, and catalog.

### `async def battlepass(self, account: Account, *, locale: str | None = None) -> BattlepassProgress`

**Scope:** `src/services/gameplay.py` · `GameplayService`

[Source](../src/services/gameplay.py#L87)

Return the active battlepass level, XP, expiry, and next reward.

### `async def missions(self, account: Account, *, locale: str | None = None) -> list[MissionProgress]`

**Scope:** `src/services/gameplay.py` · `GameplayService`

[Source](../src/services/gameplay.py#L191)

Join the account's live mission progress with cached catalog definitions.

### `async def penalties(self, account: Account) -> list[Penalty]`

**Scope:** `src/services/gameplay.py` · `GameplayService`

[Source](../src/services/gameplay.py#L225)

Fetch and normalize an account's current Riot matchmaking penalties.

### `def _mission_progress(row: Any, definitions: dict[str, dict[str, Any]], locale: str | None) -> MissionProgress | None`

**Scope:** `src/services/gameplay.py` · `GameplayService`

[Source](../src/services/gameplay.py#L335)

Normalize one Riot mission row and its objective progress for display.

### `async def _reward(self, levels: list[dict[str, Any]], level: int, locale: str | None) -> Reward`

**Scope:** `src/services/gameplay.py` · `GameplayService`

[Source](../src/services/gameplay.py#L416)

Resolve the next battlepass reward to display data, including its icon.

### `def _api_data(value: Any) -> list[dict[str, Any]]`

**Scope:** `src/services/gameplay.py` · `module`

[Source](../src/services/gameplay.py#L473)

Return validated API metadata rows.

### `def _rows(value: Any) -> list[dict[str, Any]]`

**Scope:** `src/services/gameplay.py` · `module`

[Source](../src/services/gameplay.py#L478)

Reject malformed battlepass containers and rows at the API boundary.

### `class GameplayUnavailableError(RuntimeError)`

**Scope:** `src/services/gameplay.py` · `module`

[Source](../src/services/gameplay.py#L485)

Riot did not return usable gameplay data.

## `src/services/http.py`

Shared Riot HTTP transport with URL redaction and per-host rate-limit backoff.

### `def _safe_log_url(url: str) -> str`

**Scope:** `src/services/http.py` · `module`

[Source](../src/services/http.py#L26)

Remove credentials, query data, and UUID path segments from a URL.

### `class HTTPResult`

**Scope:** `src/services/http.py` · `module`

[Source](../src/services/http.py#L46)

Hold an HTTP response status and decoded body.

### `class HTTPClient`

**Scope:** `src/services/http.py` · `module`

[Source](../src/services/http.py#L53)

Own a reusable aiohttp session and normalize transport failures.

### `def __init__(self, config: Settings) -> None`

**Scope:** `src/services/http.py` · `HTTPClient`

[Source](../src/services/http.py#L56)

Store request settings and initialize session and rate-limit state.

### `async def start(self) -> None`

**Scope:** `src/services/http.py` · `HTTPClient`

[Source](../src/services/http.py#L62)

Create the shared aiohttp session with configured timeout and pool limits.

### `async def close(self) -> None`

**Scope:** `src/services/http.py` · `HTTPClient`

[Source](../src/services/http.py#L68)

Close the shared session when it has been started and remains open.

### `async def request(self, method: str, url: str, *, headers: dict[str, str] | None = None, json: Any = None, data: Any = None) -> HTTPResult`

**Scope:** `src/services/http.py` · `HTTPClient`

[Source](../src/services/http.py#L73)

Send a request, decode its body, and apply per-host rate-limit backoff.

Raises
------
RuntimeError: If the client has not been started.
HTTPFailureError: If the request is rate-limited, times out, fails at the
transport layer, or its response body cannot be decoded.

### `def _retry_after(self, value: str | None) -> int`

**Scope:** `src/services/http.py` · `HTTPClient`

[Source](../src/services/http.py#L132)

Parse Retry-After seconds or an HTTP date and clamp the backoff.

### `class HTTPFailureError(RuntimeError)`

**Scope:** `src/services/http.py` · `module`

[Source](../src/services/http.py#L147)

Raised for rate limits, transport/decoding failures, and request timeouts.

### `class RateLimitedError(HTTPFailureError)`

**Scope:** `src/services/http.py` · `module`

[Source](../src/services/http.py#L151)

Expose the remaining host cooldown to callers that can defer a lookup.

### `def __init__(self, retry_after: float) -> None`

**Scope:** `src/services/http.py` · `RateLimitedError`

[Source](../src/services/http.py#L154)

Retain the failure message and a nonnegative retry delay.

## `src/services/matches.py`

Fetch a linked account's recent matches and reduce them for display.

### `class MatchesUnavailableError(RuntimeError)`

**Scope:** `src/services/matches.py` · `module`

[Source](../src/services/matches.py#L32)

Raised when Riot's match history cannot be loaded.

### `class PlayerStats`

**Scope:** `src/services/matches.py` · `module`

[Source](../src/services/matches.py#L37)

One player's result and combat numbers in a single match.

### `def headshot_percent(self) -> int | None`

**Scope:** `src/services/matches.py` · `PlayerStats`

[Source](../src/services/matches.py#L53)

Share of hits that landed on the head, or ``None``.

### `def combat_score(self) -> int | None`

**Scope:** `src/services/matches.py` · `PlayerStats`

[Source](../src/services/matches.py#L60)

Average combat score per round, or ``None``.

### `class MatchSummary`

**Scope:** `src/services/matches.py` · `module`

[Source](../src/services/matches.py#L68)

One finished match, reduced to the numbers a profile card shows.

### `def player(self, puuid: str) -> PlayerStats | None`

**Scope:** `src/services/matches.py` · `MatchSummary`

[Source](../src/services/matches.py#L76)

Return the requested player's stats from this match.

### `class MatchesService`

**Scope:** `src/services/matches.py` · `module`

[Source](../src/services/matches.py#L81)

Fetch recent match identifiers, then cache each reduced match for good.

### `def __init__(self, http: HTTPClient, auth: AuthService) -> None`

**Scope:** `src/services/matches.py` · `MatchesService`

[Source](../src/services/matches.py#L84)

Bind the shared services and start empty history and match caches.

### `async def recent(self, account: Account, *, limit: int = RECENT_MATCH_LIMIT, queue: str | None = None) -> list[MatchSummary]`

**Scope:** `src/services/matches.py` · `MatchesService`

[Source](../src/services/matches.py#L104)

Return the account's most recent team matches, newest first.

### `async def ranked_changes(self, account: Account) -> dict[str, int]`

**Scope:** `src/services/matches.py` · `MatchesService`

[Source](../src/services/matches.py#L130)

Return each recent competitive match's RR change for one account.

### `async def _recent_entries(self, account: Account, headers: dict[str, str]) -> tuple[tuple[str, str | None], ...]`

**Scope:** `src/services/matches.py` · `MatchesService`

[Source](../src/services/matches.py#L177)

Return cached or freshly fetched match identifiers and their queues.

### `async def _summaries_for(self, account: Account, headers: dict[str, str], match_ids: list[str]) -> list[MatchSummary]`

**Scope:** `src/services/matches.py` · `MatchesService`

[Source](../src/services/matches.py#L229)

Return reduced matches, fetching only the ones not already cached.

### `def _store_summaries(self, match_ids: list[str], responses: list[HTTPResult | None], found: dict[str, MatchSummary]) -> None`

**Scope:** `src/services/matches.py` · `MatchesService`

[Source](../src/services/matches.py#L287)

Reduce successful match responses and cooldown the failed ones.

### `def _match_request(http: HTTPClient, region: str | None, match_id: str) -> Any`

**Scope:** `src/services/matches.py` · `module`

[Source](../src/services/matches.py#L316)

Build one authenticated match-detail request for a batch.

### `def _summary(match_id: str, raw: dict[str, Any]) -> MatchSummary | None`

**Scope:** `src/services/matches.py` · `module`

[Source](../src/services/matches.py#L329)

Reduce one match-details payload, dropping matches without a team result.

### `def _hits_by_player(rounds: Any) -> dict[str, tuple[int, int]]`

**Scope:** `src/services/matches.py` · `module`

[Source](../src/services/matches.py#L385)

Return headshot and total hit counts per player across every round.

## `src/services/moderation.py`

Owner-managed moderation bans, custom regex rules, and retained history.

### `def compile_custom_pattern(pattern: str) -> re.Pattern[str]`

**Scope:** `src/services/moderation.py` · `module`

[Source](../src/services/moderation.py#L28)

Compile a case-insensitive custom ban regex after its length check.

### `def _identity_text(username: str | None, region: str | None) -> str`

**Scope:** `src/services/moderation.py` · `module`

[Source](../src/services/moderation.py#L38)

Build the text matched by custom ban regexes.

### `def _matches_patterns(patterns: Sequence[re.Pattern[str]], username: str | None, region: str | None) -> bool`

**Scope:** `src/services/moderation.py` · `module`

[Source](../src/services/moderation.py#L43)

Return whether any compiled custom ban regex fully matches the identity.

### `class ModerationService`

**Scope:** `src/services/moderation.py` · `module`

[Source](../src/services/moderation.py#L55)

Cache active bans and custom regex rules and record ban history.

### `def __init__(self) -> None`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L58)

Start with no cached bans; call load before serving interactions.

### `async def _load_once(self) -> bool`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L70)

Read and apply the ban and pattern-ban caches, returning whether applied.

### `async def load(self) -> None`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L110)

Cache the users and servers that are currently banned.

### `async def reload(self) -> None`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L114)

Force a complete reload, retrying if a local mutation discards it.

### `async def refresh_if_stale(self, max_age: float = REFRESH_SECONDS) -> None`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L121)

Reload cached bans when they are older than ``max_age`` seconds.

### `def is_banned(self, user_id: int | None, guild_id: int | None) -> bool`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L137)

Return whether a user is banned globally or the guild server is banned.

### `def is_pattern_banned(self, user_id: int | None) -> bool`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L143)

Return whether a user is blocked by a stored custom ban rule.

### `def mark_if_pattern_banned(self, user_id: int, username: str | None, region: str | None) -> bool`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L147)

Cache a user as pattern-banned when their linked identity matches.

### `async def ban(self, target_type: str, target_id: int, reason: str | None, actor_id: int) -> tuple[bool, int]`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L157)

Ban a target, returning whether the state changed and its ban count.

### `async def unban(self, target_type: str, target_id: int, reason: str | None, actor_id: int) -> tuple[bool, int]`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L193)

Unban a target, returning whether the state changed and its ban count.

### `async def ban_pattern(self, pattern: str, reason: str | None, actor_id: int) -> bool`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L230)

Activate a custom regex rule, returning whether it changed.

### `async def unban_pattern(self, pattern: str, reason: str | None, actor_id: int) -> bool`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L268)

Deactivate a custom regex rule, returning whether it changed.

### `async def _reload_after_pattern_change(self) -> None`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L296)

Refresh the cache without failing a saved write on a read outage.

### `async def ban_count(self, target_type: str, target_id: int) -> int`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L306)

Return how many ban events a target has recorded.

### `async def latest_ban(self, target_type: str, target_id: int) -> ModerationEvent | None`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L311)

Return the most recent ban event for a target, if any.

### `async def _target(self, target_type: str, target_id: int, actor_id: int) -> ModerationTarget`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L324)

Return the target row, creating it once despite concurrent bans.

### `async def _ban_count(self, target_type: str, target_id: int, connection: BaseDBAsyncClient | None = None) -> int`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L335)

Count ban events, optionally inside the caller's transaction.

### `def _cache(self, target_type: str, target_id: int, active: bool) -> None`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L349)

Add or remove one target from the in-memory ban sets.

### `def _check_target_type(target_type: str) -> None`

**Scope:** `src/services/moderation.py` · `ModerationService`

[Source](../src/services/moderation.py#L358)

Reject target types other than a user or a server.

## `src/services/profile.py`

Fetch a linked account's VALORANT identity, rank, and account level.

### `class ProfileUnavailableError(RuntimeError)`

**Scope:** `src/services/profile.py` · `module`

[Source](../src/services/profile.py#L26)

Raised when Riot's profile endpoints cannot be used.

### `class EquippedSkin`

**Scope:** `src/services/profile.py` · `module`

[Source](../src/services/profile.py#L31)

One weapon slot's equipped skin, chroma, and gun buddy.

### `class PlayerProfile`

**Scope:** `src/services/profile.py` · `module`

[Source](../src/services/profile.py#L41)

Identity, rank, and level data for one linked account.

### `def xp_target(self) -> int | None`

**Scope:** `src/services/profile.py` · `PlayerProfile`

[Source](../src/services/profile.py#L56)

XP needed for the next level when progress is known.

### `class ProfileService`

**Scope:** `src/services/profile.py` · `module`

[Source](../src/services/profile.py#L63)

Fetch and cache one account's profile for a few minutes.

### `def __init__(self, http: HTTPClient, auth: AuthService, catalog: CatalogService) -> None`

**Scope:** `src/services/profile.py` · `ProfileService`

[Source](../src/services/profile.py#L66)

Bind the shared services and start an empty per-account cache.

### `async def profile(self, account: Account) -> PlayerProfile`

**Scope:** `src/services/profile.py` · `ProfileService`

[Source](../src/services/profile.py#L77)

Return the account's profile, reusing a recent result when possible.

### `async def _fetch(self, account: Account) -> PlayerProfile`

**Scope:** `src/services/profile.py` · `ProfileService`

[Source](../src/services/profile.py#L97)

Fetch the loadout, account XP, and MMR payloads and normalize them.

### `def _parse(loadout: dict[str, Any], xp: dict[str, Any], mmr: dict[str, Any], act_id: str | None) -> PlayerProfile`

**Scope:** `src/services/profile.py` · `ProfileService`

[Source](../src/services/profile.py#L124)

Normalize the three Riot payloads into one profile record.

### `def _equipped_skins(loadout: dict[str, Any]) -> tuple[EquippedSkin, ...]`

**Scope:** `src/services/profile.py` · `module`

[Source](../src/services/profile.py#L165)

Return the loadout's equipped weapons, skipping malformed entries.

### `def _profile_request(http: HTTPClient, url: str) -> Any`

**Scope:** `src/services/profile.py` · `module`

[Source](../src/services/profile.py#L186)

Build one authenticated profile request for a batch.

### `def _competitive(mmr: dict[str, Any]) -> dict[str, Any]`

**Scope:** `src/services/profile.py` · `module`

[Source](../src/services/profile.py#L195)

Return the competitive queue block of an MMR payload.

### `def _peak_tier(seasonal: dict[str, Any]) -> int | None`

**Scope:** `src/services/profile.py` · `module`

[Source](../src/services/profile.py#L204)

Return the highest competitive tier recorded across every act.

## `src/services/quotas.py`

In-memory sliding-window quotas for user-initiated Riot work.

### `class QuotaLimit`

**Scope:** `src/services/quotas.py` · `module`

[Source](../src/services/quotas.py#L11)

Hold one allowed event count within a sliding time window.

### `class QuotaExceededError(RuntimeError)`

**Scope:** `src/services/quotas.py` · `module`

[Source](../src/services/quotas.py#L18)

Report that a quota window is full and when it next admits an event.

### `def __init__(self, retry_after: float) -> None`

**Scope:** `src/services/quotas.py` · `QuotaExceededError`

[Source](../src/services/quotas.py#L21)

Retain the positive number of seconds until the oldest event expires.

### `class CommandQuota`

**Scope:** `src/services/quotas.py` · `module`

[Source](../src/services/quotas.py#L27)

Track per-user events in memory with sliding hourly and daily windows.

### `def __init__(self) -> None`

**Scope:** `src/services/quotas.py` · `CommandQuota`

[Source](../src/services/quotas.py#L39)

Start with no recorded events.

### `def _recent(self, user_id: int, bucket: str, now: float) -> list[float]`

**Scope:** `src/services/quotas.py` · `CommandQuota`

[Source](../src/services/quotas.py#L44)

Prune events older than every window and return the remaining timestamps.

### `def retry_after(self, user_id: int, bucket: str) -> float | None`

**Scope:** `src/services/quotas.py` · `CommandQuota`

[Source](../src/services/quotas.py#L56)

Peek at a bucket and return the longest wait until an exceeded window clears.

No event is recorded, so a blocked caller does not extend its own wait.

### `def record(self, user_id: int, bucket: str) -> None`

**Scope:** `src/services/quotas.py` · `CommandQuota`

[Source](../src/services/quotas.py#L70)

Record one event if the bucket has configured limits.

### `def check(self, user_id: int, bucket: str) -> float | None`

**Scope:** `src/services/quotas.py` · `CommandQuota`

[Source](../src/services/quotas.py#L78)

Record one event unless a window is full and return the blocking wait.

## `src/services/riot_values.py`

Shared parsing helpers for values returned by Riot and VALORANT-API.

### `def nonnegative(value: Any) -> int | None`

**Scope:** `src/services/riot_values.py` · `module`

[Source](../src/services/riot_values.py#L9)

Convert a non-Boolean value to a nonnegative integer when possible.

### `def positive(value: Any) -> int | None`

**Scope:** `src/services/riot_values.py` · `module`

[Source](../src/services/riot_values.py#L20)

Convert a value to a positive integer or return ``None``.

### `def identifier(value: Any) -> str | None`

**Scope:** `src/services/riot_values.py` · `module`

[Source](../src/services/riot_values.py#L25)

Return a usable Riot identifier, ignoring the empty UUID placeholder.

### `def parse_datetime(value: Any) -> datetime | None`

**Scope:** `src/services/riot_values.py` · `module`

[Source](../src/services/riot_values.py#L32)

Parse an ISO timestamp, assuming UTC when it carries no offset.

## `src/services/shop.py`

Normalize authenticated VALORANT shop, featured bundle, and wallet data.

### `class Offer`

**Scope:** `src/services/shop.py` · `module`

[Source](../src/services/shop.py#L54)

Represent a skin offer with its standard price and optional discount.

### `class AccessoryOffer`

**Scope:** `src/services/shop.py` · `module`

[Source](../src/services/shop.py#L65)

Represent one accessory and its Kingdom Credit price.

### `class FeaturedBundleItem`

**Scope:** `src/services/shop.py` · `module`

[Source](../src/services/shop.py#L73)

Represent one account-specific item and its exact bundle offer pricing.

### `class FeaturedBundle`

**Scope:** `src/services/shop.py` · `module`

[Source](../src/services/shop.py#L84)

Represent one currently featured bundle from an account's storefront.

### `class ShopData`

**Scope:** `src/services/shop.py` · `module`

[Source](../src/services/shop.py#L97)

Hold account-specific shop offers and separate display/cache expiries.

### `class ShopService`

**Scope:** `src/services/shop.py` · `module`

[Source](../src/services/shop.py#L111)

Retrieve and normalize Riot storefronts and wallet balances.

### `def __init__(self, config: Settings, http: HTTPClient, auth: AuthService, catalog: CatalogService, quotas: CommandQuota | None = None, stats: ShopStatsService | None = None) -> None`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L114)

Bind dependencies and initialize storefront data and per-account locks.

### `def _account_lock(self, account_id: str) -> asyncio.Lock`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L134)

Return the shared in-process lock used for one account's shop requests.

### `async def clear_cached_storefront(self, account_id: str) -> None`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L138)

Remove an account's cached storefront after coordinating with active fetches.

### `async def clear_all_cached_storefronts(self) -> int`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L144)

Clear every cached storefront under its account lock.

### `def prune_expired(self) -> None`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L153)

Release expired storefronts, including accounts no longer queried.

### `async def storefront(self, account: Account, *, use_cache: bool = True, quota_user_id: int | None = None) -> ShopData`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L168)

Return a fresh or unexpired cached storefront for the linked account.

A ``quota_user_id`` charges only cache misses; background jobs omit it and
stay exempt from user quotas.

### `async def _fetch_storefront(self, account: Account, headers: dict[str, str]) -> ShopData`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L230)

Fetch, repair claims, normalize all shop offers, and cache the result.

### `def _night_market(self, raw: dict[str, Any], now: int, fallback_expires: int) -> tuple[list[Offer], int | None, bool]`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L349)

Parse Night Market offers and flag any entry the catalog could not resolve.

### `def _featured_bundles(self, raw: dict[str, Any], now: int) -> list[FeaturedBundle]`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L387)

Parse featured bundles and their account-specific item pricing.

### `async def _storefront_request(self, account: Account, headers: dict[str, str]) -> HTTPResult`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L454)

Request one regional storefront with a shared transient failure cooldown.

### `async def wallet(self, account: Account) -> dict[str, int]`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L487)

Return VP, Radianite, and Kingdom Credit balances for an account.

### `async def accessory_offers(self, data: ShopData) -> list[AccessoryOffer]`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L516)

Resolve the storefront's accessory rewards and their Kingdom Credit prices.

### `def _raw_offers(raw: dict[str, Any]) -> list[dict[str, Any]]`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L543)

Extract the raw single-item store offers across Riot response shapes.

### `def _offer_prices(self, raw: dict[str, Any]) -> dict[str, int]`

**Scope:** `src/services/shop.py` · `ShopService`

[Source](../src/services/shop.py#L550)

Build a skin-offer-to-VP-price lookup from the storefront payload.

### `class ShopUnavailableError(RuntimeError)`

**Scope:** `src/services/shop.py` · `module`

[Source](../src/services/shop.py#L565)

Raised when Riot does not return a usable storefront or wallet.

### `def _int_at_least(value: Any, minimum: int) -> int | None`

**Scope:** `src/services/shop.py` · `module`

[Source](../src/services/shop.py#L569)

Parse an integer only when it meets the requested minimum.

### `def _mapping(value: Any) -> dict[str, Any]`

**Scope:** `src/services/shop.py` · `module`

[Source](../src/services/shop.py#L580)

Treat malformed optional mappings as absent.

### `def _rows(value: Any) -> list[dict[str, Any]]`

**Scope:** `src/services/shop.py` · `module`

[Source](../src/services/shop.py#L585)

Keep only mapping entries from an optional Riot list.

### `def _vp_price(value: Any, currency_uuid: str) -> int | None`

**Scope:** `src/services/shop.py` · `module`

[Source](../src/services/shop.py#L594)

Return a price only when the source entry explicitly uses VALORANT Points.

## `src/services/shop_stats.py`

Persist deduplicated storefront offer observations and learned skin prices.

### `class ShopStatsService`

**Scope:** `src/services/shop_stats.py` · `module`

[Source](../src/services/shop_stats.py#L25)

Record deduplicated storefront offers and standard observed skin prices.

### `def __init__(self, secret: str) -> None`

**Scope:** `src/services/shop_stats.py` · `ShopStatsService`

[Source](../src/services/shop_stats.py#L28)

Keep the operator secret used to pseudonymize linked account IDs.

### `def account_key(self, puuid: str) -> str`

**Scope:** `src/services/shop_stats.py` · `ShopStatsService`

[Source](../src/services/shop_stats.py#L32)

Return a stable one-way key for shop-window deduplication.

### `async def record(self, account: Account, data: ShopData, *, bundle_prices: dict[str, tuple[str, int]] | None = None) -> None`

**Scope:** `src/services/shop_stats.py` · `ShopStatsService`

[Source](../src/services/shop_stats.py#L36)

Persist observed daily and Night Market offers and price changes.

### `async def _record_prices(self, prices: dict[str, tuple[str, int]]) -> None`

**Scope:** `src/services/shop_stats.py` · `ShopStatsService`

[Source](../src/services/shop_stats.py#L100)

Persist only changed standard prices for observed items.

### `async def load_prices(self) -> dict[str, int]`

**Scope:** `src/services/shop_stats.py` · `ShopStatsService`

[Source](../src/services/shop_stats.py#L130)

Return all persisted standard item prices keyed by item UUID.

### `async def prune_shop_stats(cutoff: datetime, *, batch_size: int = 5000) -> int`

**Scope:** `src/services/shop_stats.py` · `module`

[Source](../src/services/shop_stats.py#L135)

Delete storefront observations older than the cutoff and return the count.

### `def _window_expires(expires: int) -> datetime`

**Scope:** `src/services/shop_stats.py` · `module`

[Source](../src/services/shop_stats.py#L152)

Give countdowns near a UTC midnight reset the same observation key.

### `def _english_name(english: str, fallback: str, identifier: str) -> str`

**Scope:** `src/services/shop_stats.py` · `module`

[Source](../src/services/shop_stats.py#L159)

Return a bounded English skin label for public aggregate reports.

## `src/services/topgg.py`

Post bot statistics to top.gg when an API token is configured.

### `async def post_stats(http: HTTPClient, *, token: str, bot_id: int, server_count: int, shard_count: int | None = None) -> None`

**Scope:** `src/services/topgg.py` · `module`

[Source](../src/services/topgg.py#L11)

Post the guild and shard counts to top.gg.

Raises
------
HTTPFailureError: If top.gg rejects the request or the transport fails.

## `src/services/valorant_status.py`

Fetch and parse Riot's public VALORANT service status feeds.

### `class StatusUnavailableError(RuntimeError)`

**Scope:** `src/services/valorant_status.py` · `module`

[Source](../src/services/valorant_status.py#L24)

Raised when Riot's status feed cannot be loaded or decoded.

### `class StatusEntry`

**Scope:** `src/services/valorant_status.py` · `module`

[Source](../src/services/valorant_status.py#L29)

One maintenance or incident reported by Riot.

### `class RegionStatus`

**Scope:** `src/services/valorant_status.py` · `module`

[Source](../src/services/valorant_status.py#L40)

The current status entries of one region.

### `class _CacheEntry`

**Scope:** `src/services/valorant_status.py` · `module`

[Source](../src/services/valorant_status.py#L48)

A validated status payload with its expiry.

### `def _locale_code(locale: object | None) -> str`

**Scope:** `src/services/valorant_status.py` · `module`

[Source](../src/services/valorant_status.py#L55)

Map a Discord locale to the underscore code the status feed uses.

### `def _texts(value: Any) -> list[tuple[str, str]]`

**Scope:** `src/services/valorant_status.py` · `module`

[Source](../src/services/valorant_status.py#L64)

Return the locale and content pairs of a status text list.

### `def _translate(texts: list[tuple[str, str]], locale: object | None) -> str | None`

**Scope:** `src/services/valorant_status.py` · `module`

[Source](../src/services/valorant_status.py#L78)

Pick the preferred translation, falling back to English then the first.

### `def _datetime(value: Any) -> datetime | None`

**Scope:** `src/services/valorant_status.py` · `module`

[Source](../src/services/valorant_status.py#L90)

Parse an ISO timestamp, assuming UTC when it carries no offset.

### `def _latest_update(updates: Any) -> tuple[dict[str, Any] | None, datetime | None]`

**Scope:** `src/services/valorant_status.py` · `module`

[Source](../src/services/valorant_status.py#L101)

Return the newest published update and its timestamp.

### `def _entry(raw: dict[str, Any], kind: str, locale: object | None) -> StatusEntry | None`

**Scope:** `src/services/valorant_status.py` · `module`

[Source](../src/services/valorant_status.py#L120)

Normalize one feed entry, dropping archived or unusable records.

### `class StatusService`

**Scope:** `src/services/valorant_status.py` · `module`

[Source](../src/services/valorant_status.py#L159)

Fetch Riot's public status feed and cache it per region.

### `def __init__(self, http: HTTPClient, *, ttl: float = CACHE_TTL_SECONDS) -> None`

**Scope:** `src/services/valorant_status.py` · `StatusService`

[Source](../src/services/valorant_status.py#L162)

Bind the shared HTTP client and start an empty per-region cache.

### `def region_for(region: str | None) -> str`

**Scope:** `src/services/valorant_status.py` · `StatusService`

[Source](../src/services/valorant_status.py#L170)

Return the supported status region closest to a game account region.

### `async def status(self, region: str | None, locale: object | None = None) -> RegionStatus`

**Scope:** `src/services/valorant_status.py` · `StatusService`

[Source](../src/services/valorant_status.py#L175)

Return the current incidents and maintenance for one region.

### `async def _payload(self, region: str) -> dict[str, Any]`

**Scope:** `src/services/valorant_status.py` · `StatusService`

[Source](../src/services/valorant_status.py#L195)

Fetch or reuse one region's validated status payload.

## `src/views/__init__.py`

Public timestamp and owner-scoped Discord component exports.

## `src/views/components.py`

Persistent interactive controls scoped to the Discord user who created them.

### `def select_custom_id(action: str, owner_id: int, payload: str) -> str`

**Scope:** `src/views/components.py` · `module`

[Source](../src/views/components.py#L26)

Build the persistent select custom ID shared by menus and their handlers.

### `def without_clicked_button(interaction: discord.Interaction[Any]) -> discord.ui.View | None`

**Scope:** `src/views/components.py` · `module`

[Source](../src/views/components.py#L31)

Keep the other controls when a DM action has been completed.

### `async def _reject_other_owner(interaction: discord.Interaction[Any], owner_id: int, key: str) -> bool`

**Scope:** `src/views/components.py` · `module`

[Source](../src/views/components.py#L47)

Allow the recorded owner and refuse the control to everybody else.

### `async def _dispatch(interaction: discord.Interaction[Any], action: str, payload: str, key: str) -> None`

**Scope:** `src/views/components.py` · `module`

[Source](../src/views/components.py#L66)

Run the handler registered for an owned control.

### `class OwnedActionButton(discord.ui.DynamicItem[discord.ui.Button])`

**Scope:** `src/views/components.py` · `module`

[Source](../src/views/components.py#L93)

Create a persistent button whose action can only be used by its owner.

### `def __init__(self, action: str, owner_id: int, payload: str = '', *, label: str | None = None, emoji: str | None = None, style: discord.ButtonStyle = discord.ButtonStyle.secondary, disabled: bool = False) -> None`

**Scope:** `src/views/components.py` · `OwnedActionButton`

[Source](../src/views/components.py#L96)

Build a stable custom ID containing the action, owner, and payload.

### `async def from_custom_id(cls, _interaction: discord.Interaction[Any], item: discord.ui.Item[Any], match: re.Match[str]) -> OwnedActionButton`

**Scope:** `src/views/components.py` · `OwnedActionButton`

[Source](../src/views/components.py#L122)

Reconstruct a persistent button from its custom ID and visible style.

### `async def interaction_check(self, interaction: discord.Interaction[Any]) -> bool`

**Scope:** `src/views/components.py` · `OwnedActionButton`

[Source](../src/views/components.py#L140)

Block maintenance or a ban before rejecting other owners' controls.

### `async def callback(self, interaction: discord.Interaction[Any]) -> None`

**Scope:** `src/views/components.py` · `OwnedActionButton`

[Source](../src/views/components.py#L148)

Dispatch the button action to its registered handler inside a trace.

### `def selected_values(interaction: discord.Interaction[Any], custom_id: str) -> set[str]`

**Scope:** `src/views/components.py` · `module`

[Source](../src/views/components.py#L155)

Read the values actually offered by this message's matching select menu.

### `class OwnedSelect(discord.ui.DynamicItem[discord.ui.Select])`

**Scope:** `src/views/components.py` · `module`

[Source](../src/views/components.py#L169)

Create a persistent select menu whose action is restricted to its owner.

### `def __init__(self, action: str, owner_id: int, payload: str = '', *, placeholder: str | None = None, options: list[discord.SelectOption] | None = None, empty_option_label: str | None = None) -> None`

**Scope:** `src/views/components.py` · `OwnedSelect`

[Source](../src/views/components.py#L172)

Build a stable custom ID and a translated placeholder when options are empty.

### `async def from_custom_id(cls, interaction: discord.Interaction[Any], item: discord.ui.Item[Any], match: re.Match[str]) -> OwnedSelect`

**Scope:** `src/views/components.py` · `OwnedSelect`

[Source](../src/views/components.py#L204)

Reconstruct a persistent select menu from its ID and current options.

### `async def interaction_check(self, interaction: discord.Interaction[Any]) -> bool`

**Scope:** `src/views/components.py` · `OwnedSelect`

[Source](../src/views/components.py#L223)

Block maintenance or a ban before rejecting other owners' controls.

### `async def callback(self, interaction: discord.Interaction[Any]) -> None`

**Scope:** `src/views/components.py` · `OwnedSelect`

[Source](../src/views/components.py#L231)

Dispatch the selected value with the menu payload to its registered handler.

### `def _error_embed(message: str) -> discord.Embed`

**Scope:** `src/views/components.py` · `module`

[Source](../src/views/components.py#L242)

Build a compact red embed for an invalid or unavailable component action.

## `src/views/notices.py`

Delivery wrapper that appends pending dev notices to interaction handlers.

### `def after_interaction(callback: Callable[Concatenate[Any, discord.Interaction[Any], P], Awaitable[Result]]) -> Callable[Concatenate[Any, discord.Interaction[Any], P], Coroutine[Any, Any, Result]]`

**Scope:** `src/views/notices.py` · `module`

[Source](../src/views/notices.py#L16)

Deliver pending dev notices after a view method's interaction callback.

## `src/views/shop.py`

Shared shop presentation for slash commands and scheduled notifications.

### `def _price_line(currency: str, final_price: int, original_price: int | None = None, discount_percent: int | None = None, *, translator: BotFraggTranslator, locale: discord.Locale | str | None) -> str`

**Scope:** `src/views/shop.py` · `module`

[Source](../src/views/shop.py#L31)

Format a current price and any original price discount on one line.

### `def offer_cards(header: str, offers: list[Offer], currency: str, *, link_item_image: bool, unknown_skin_name: str, translator: BotFraggTranslator, emoji_service: ApplicationEmojiService | None = None, header_colour: int = 2105893, locale: discord.Locale | str | None = None) -> list[discord.Embed]`

**Scope:** `src/views/shop.py` · `module`

[Source](../src/views/shop.py#L58)

Render a heading and one tier-coloured embed for each skin offer.

### `def add_skin_selector(controls: discord.ui.View, owner_id: int, offers: list[Offer], expires: int, emoji_service: ApplicationEmojiService, translator: BotFraggTranslator, locale: discord.Locale) -> None`

**Scope:** `src/views/shop.py` · `module`

[Source](../src/views/shop.py#L99)

Add a menu containing only the skin offers rendered beside it.

### `def add_account_selector(controls: discord.ui.View, owner_id: int, mode: str, current: str, *, accounts: Sequence[Account], hide_ign: bool = False, translator: BotFraggTranslator, locale: discord.Locale) -> None`

**Scope:** `src/views/shop.py` · `module`

[Source](../src/views/shop.py#L141)

Render an account selector from prepared accounts and current name privacy.

### `def add_shop_mode_buttons(controls: discord.ui.View, owner_id: int, puuid: str, data: ShopData, translator: BotFraggTranslator, locale: discord.Locale) -> None`

**Scope:** `src/views/shop.py` · `module`

[Source](../src/views/shop.py#L177)

Add shortcuts to the other storefront modes available for this shop.

### `def night_market_view(bot: BotFraggBot, interaction: discord.Interaction, data: ShopData, username: str, puuid: str, *, accounts: Sequence[Account], vp: str, hide_ign: bool, mode: str) -> tuple[list[discord.Embed], discord.ui.View]`

**Scope:** `src/views/shop.py` · `module`

[Source](../src/views/shop.py#L215)

Render Night Market offers and controls without further preparation waits.

## `src/views/ui.py`

VALORANT cog presentation helpers for names, views, embeds, and errors.

### `class EmbedMessage(TypedDict)`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L22)

Keyword arguments for an embed response with optional controls.

### `def _mask_ign(username: str) -> str`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L36)

Mask a Riot ID while keeping enough for its owner to recognise it.

### `def _account_display_name(username: str, *, hide_ign: bool) -> str`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L46)

Return a markdown-safe Riot ID, masking it when the user hides it.

### `async def account_viewer(interaction: discord.Interaction[Any], account: Account) -> tuple[Account, bool, str] | None`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L51)

Reload an owned account and return it with its hide flag and display label.

### `def account_autocomplete_choices(accounts: list[Account], current: str) -> list[app_commands.Choice[str]]`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L64)

Format account-name matches for Discord's bounded autocomplete menu.

### `def view(*items: discord.ui.Item) -> discord.ui.View`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L77)

Create a persistent view containing the supplied Discord components.

### `def link_buttons(translator: BotFraggTranslator, locale: discord.Locale | str | None, links: Iterable[tuple[str, str]]) -> discord.ui.View`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L85)

Build a persistent view of localized link buttons.

### `def embed(message: str | None = None, *, colour: int = RED, title: str | None = None) -> discord.Embed`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L99)

Build a standard BotFragg embed with optional description, title, and colour.

### `def translated(interaction: discord.Interaction[Any], key: str, **arguments: object) -> str`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L106)

Format one message using the caller's Discord locale.

### `def localized_embed(interaction: discord.Interaction, description_key: str | None = None, *, title_key: str | None = None, description_args: dict[str, object] | None = None, title_args: dict[str, object] | None = None) -> discord.Embed`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L113)

Build an embed from catalog message IDs and the caller's locale.

### `async def _respond(interaction: discord.Interaction, text: str, *, colour: int) -> None`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L132)

Send a private embed through whichever interaction response path is open.

### `async def error(interaction: discord.Interaction, message: str | Exception, **arguments: object) -> None`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L141)

Send a private error embed using the interaction's available response path.

### `async def quota_error(interaction: discord.Interaction, retry_after: float) -> None`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L154)

Send the shared private quota error with its relative retry time.

### `async def info(interaction: discord.Interaction, message: str, **arguments: object) -> None`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L163)

Send a private informational embed for a benign, non-failure outcome.

### `async def unexpected_error(interaction: discord.Interaction, exception: Exception) -> None`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L172)

Log an unexpected interaction failure and send a private generic response.

### `async def accessory(catalog: Any, item_type: str, identifier: str | None) -> Accessory | None`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L188)

Resolve one equipped cosmetic, ignoring metadata failures.

### `def skin_video_options(skin: Skin, translator: BotFraggTranslator, locale: discord.Locale) -> list[discord.SelectOption]`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L200)

List playable levels and chromas within Discord's select-menu limit.

### `def skin_video(skin: Skin, variant_uuid: str, translator: BotFraggTranslator, locale: discord.Locale) -> tuple[str, str] | None`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L234)

Return the display name and inspect video for one level or chroma.

### `def timestamp(value: int | float | datetime, style: discord.utils.TimestampStyle = 'R') -> str`

**Scope:** `src/views/ui.py` · `module`

[Source](../src/views/ui.py#L268)

Format a timestamp as a Discord inline timestamp using the requested style.

## `src/views/video_menus.py`

Shared two-step skin-video menus used by the shop and loadout commands.

### `class VideoMenu`

**Scope:** `src/views/video_menus.py` · `module`

[Source](../src/views/video_menus.py#L17)

Identify one command's video-menu actions and message keys.

### `async def open_video_menu(interaction: discord.Interaction, payload: str, menu: VideoMenu, catalog: Any, emoji_service: Any, translator: BotFraggTranslator) -> None`

**Scope:** `src/views/video_menus.py` · `module`

[Source](../src/views/video_menus.py#L46)

Open a private level/chroma video menu for one selected skin.

### `async def send_video(interaction: discord.Interaction, payload: str, menu: VideoMenu, catalog: Any, emoji_service: Any, translator: BotFraggTranslator) -> None`

**Scope:** `src/views/video_menus.py` · `module`

[Source](../src/views/video_menus.py#L105)

Privately return the selected level or chroma inspect video.
