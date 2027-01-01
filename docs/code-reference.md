# Repository code reference

This guide describes key project files and how the application is
organized. The [API reference](api-reference.md) lists every application Python
module, class, function, and method with its signature, source link, and source
docstring. Regenerate it after application documentation changes with
`uv run --frozen python tools/generate_api_reference.py`.

## Runtime flow

1. `main.py` starts `src.main.main`, which loads settings, configures logging,
   and runs `BotFraggBot`.
2. `BotFraggBot.setup_hook` initializes the database and Riot HTTP client,
   warms the catalog and application emojis, registers persistent controls,
   and loads the Discord cogs.
3. Cogs translate Discord commands and events into calls to `src.services`.
   Services own Riot requests, account operations, and catalog
   normalization, including static bundle metadata and account-scoped featured
   offers; `src.models.entities` defines the persisted records.
4. Background task cogs schedule daily alerts and periodic refreshes. Monitoring
   helpers remove sensitive fields before logs and events leave the process.

## Repository and development files

| File | Purpose |
| --- | --- |
| [.dockerignore](../.dockerignore) | Excludes secrets, runtime data, tests, and local caches from Docker build context. |
| [.env.example](../.env.example) | Lists supported environment settings with safe example values. |
| [CI workflow](../.github/workflows/ci.yml) | Requires PostgreSQL tests, Ty, Ruff, locales, API-reference freshness, and Python compilation before image builds. |
| [Issue templates](../.github/ISSUE_TEMPLATE/bug_report.yml) | Collects bug reports and feature requests as forms, and routes security reports and setup questions away from public issues. |
| [Pull request template](../.github/pull_request_template.md) | Lists the CI gates, the generated files, and the wiring each change is expected to keep in step. |
| [.gitignore](../.gitignore) | Excludes local configuration, data, build products, and test caches from Git. |
| [Pre-commit configuration](../.pre-commit-config.yaml) | Runs the same Ruff and pytest checks before commits. |
| [.python-version](../.python-version) | Selects the Python version used by uv and local tooling. |
| [AGENTS.md](../AGENTS.md) | Records the repository's setup, verification, and wiring rules for coding agents. |
| [CHANGELOG.md](../CHANGELOG.md) | Records user-visible release changes. |
| [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md) | Adopts the Contributor Covenant and names the enforcement route for contributors. |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | Documents the development environment and required checks. |
| [docs/api-reference.md](api-reference.md) | Lists application modules, classes, and callables with their signatures, source links, and docstrings. |
| [docs/code-reference.md](code-reference.md) | Maps tracked files and summarizes how runtime components work together. |
| [docs/operations.md](operations.md) | Documents health evidence, outage response, backup/restore verification, and measured database workloads. |
| [Dockerfile](../Dockerfile) | Builds the Python 3.14 BotFragg image and runs it as an unprivileged user. |
| [LICENSE](../LICENSE) | Contains the GNU GPLv3 license text. |
| [PRIVACY.md](../PRIVACY.md) | Describes BotFragg's data processing, retention, and user controls. |
| [README.md](../README.md) | Covers setup, commands, configuration, deployment, and privacy. |
| [SECURITY.md](../SECURITY.md) | Explains how to report a vulnerability and respond to exposed credentials. |
| [tos.md](../tos.md) | Contains the bot's terms of service. |
| [docker-compose.yml](../docker-compose.yml) | Defines the local production-style BotFragg service and persistent data volume. |
| [main.py](../main.py) | Invokes the application entry point for `python main.py` startup. |
| [pyproject.toml](../pyproject.toml) | Defines package metadata, dependencies, entry point, Ty, Ruff, and test settings. |
| [tools/benchmark_database.py](../tools/benchmark_database.py) | Measures synthetic alert and analytics queries in a disposable PostgreSQL schema. |
| [tools/check_locales.py](../tools/check_locales.py) | Validates Fluent catalogs, message IDs, placeholders, and localized command names. |
| [tools/verify_restore.py](../tools/verify_restore.py) | Checks restored model counts, migration history, and encrypted credentials using a read-only transaction. |
| [tools/generate_api_reference.py](../tools/generate_api_reference.py) | Generates the application API reference from source docstrings and signatures. |
| [uv.lock](../uv.lock) | Pins the resolved dependency graph for reproducible installs. |

## Packaged assets

| Path | Purpose |
| --- | --- |
| [assets/botfragg-banner.png](../assets/botfragg-banner.png) | README banner showing the featured bundle, daily shop, and Night Market. |
| [assets/botfragg-logo.png](../assets/botfragg-logo.png) | README logo. |
| [assets/emojis/bars/](../assets/emojis/bars/) | Filled and empty progress-bar emoji sources. |
| [assets/emojis/currency/](../assets/emojis/currency/) | VALORANT Points, Radianite, and Kingdom Credit emoji sources. |
| [assets/emojis/skins/](../assets/emojis/skins/) | Skin-tier emoji sources. |
| [assets/emojis/ranks/](../assets/emojis/ranks/) | Competitive-tier emoji sources, one per tier number. |
| [assets/emojis/agents/](../assets/emojis/agents/) | Agent emoji sources keyed by agent UUID. |
| [assets/emojis/queues/](../assets/emojis/queues/) | Competitive-queue emoji source. |

## Application modules

| File | Responsibility |
| --- | --- |
| [src/__init__.py](../src/__init__.py) | Defines the application package. |
| [src/bot.py](../src/bot.py) | Constructs the sharded Discord client, wires services, loads extensions, and handles command errors. |
| [src/config.py](../src/config.py) | Loads environment-backed settings and validates secrets, URLs, IDs, times, and numeric limits. |
| [src/database.py](../src/database.py) | Configures Tortoise ORM, exposes `makemigrations`, `migrate`, and `rollback` through uv, and provides database health and shard-status persistence helpers. |
| [src/health.py](../src/health.py) | Tracks job completion/failures and provides the local container health probe. |
| [src/localization.py](../src/localization.py) | Loads Fluent catalogs and translates command metadata and response text with English fallback. |
| [src/main.py](../src/main.py) | Configures process logging before starting the Discord client. |
| [src/monitoring.py](../src/monitoring.py) | Configures unified operational logging with colored console output, plain Discord log lines, and credential/sensitive-data filters. |
| [src/cogs/__init__.py](../src/cogs/__init__.py) | Defines the Discord cog package. |
| [src/cogs/dev.py](../src/cogs/dev.py) | Implements owner-only maintenance, announcement, cache-refresh, and user/server diagnostic controls. |
| [src/cogs/events.py](../src/cogs/events.py) | Records command analytics, reports guild lifecycle events, and welcomes new guilds in their system channel. |
| [src/cogs/extra.py](../src/cogs/extra.py) | Implements utility commands and persistent shard status. |
| [src/cogs/tasks.py](../src/cogs/tasks.py) | Runs scheduled alerts and refreshes and optionally forwards filtered logs to Discord. |
| [src/cogs/valorant/__init__.py](../src/cogs/valorant/__init__.py) | Defines the VALORANT cog package. |
| [src/cogs/valorant/accounts.py](../src/cogs/valorant/accounts.py) | Implements account switching, listing, and pagination commands. |
| [src/cogs/valorant/alerts.py](../src/cogs/valorant/alerts.py) | Implements user-owned skin alerts and alert-management controls. |
| [src/cogs/valorant/battlepass.py](../src/cogs/valorant/battlepass.py) | Displays battlepass and mission progress using Riot gameplay data. |
| [src/cogs/valorant/crosshair.py](../src/cogs/valorant/crosshair.py) | Displays crosshair profiles and codes, renders previews, and shares one publicly after confirmation. |
| [src/cogs/valorant/loadout.py](../src/cogs/valorant/loadout.py) | Displays the caller's equipped skins, variants, gun buddies, and inspect-video menus. |
| [src/cogs/valorant/login.py](../src/cogs/valorant/login.py) | Handles nonce-bound Riot sign-in through a private Discord modal. |
| [src/cogs/valorant/logout.py](../src/cogs/valorant/logout.py) | Clears Riot credentials or deletes the caller's account data. |
| [src/cogs/valorant/profile.py](../src/cogs/valorant/profile.py) | Renders the caller's rank, level, equipped cosmetics, and recent matches. |
| [src/cogs/valorant/penalties.py](../src/cogs/valorant/penalties.py) | Displays paginated private matchmaking-penalty summaries for the selected Riot account. |
| [src/cogs/valorant/settings.py](../src/cogs/valorant/settings.py) | Displays and updates user privacy and notification preferences. |
| [src/cogs/valorant/shop.py](../src/cogs/valorant/shop.py) | Displays daily and accessory shops, featured bundles, Night Markets, and wallet balances. |
| [src/cogs/valorant/status.py](../src/cogs/valorant/status.py) | Shows Riot's public VALORANT service status for a region. |
| [src/migrations/__init__.py](../src/migrations/__init__.py) | Exposes the Tortoise migration package. |
| [src/migrations/0001_initial.py](../src/migrations/0001_initial.py) | Creates the initial user, account, and alert schema. |
| [src/migrations/0002_add_command_analytics.py](../src/migrations/0002_add_command_analytics.py) | Adds command invocation analytics. |
| [src/migrations/0003_add_suggestions.py](../src/migrations/0003_add_suggestions.py) | Adds suggestions and unique follower records. |
| [src/migrations/0004_add_shard_status_message.py](../src/migrations/0004_add_shard_status_message.py) | Adds persistent shard-status message references. |
| [src/migrations/0005_shop_sharing_opt_in.py](../src/migrations/0005_shop_sharing_opt_in.py) | Makes cross-user shop viewing opt-in and resets existing users to private. |
| [src/migrations/0006_index_owners_and_widen_analytics.py](../src/migrations/0006_index_owners_and_widen_analytics.py) | Indexes account ownership and widens command analytics ids. |
| [src/migrations/0007_record_model_options.py](../src/migrations/0007_record_model_options.py) | Records model options that earlier migrations left out of migration state. |
| [src/migrations/0008_add_profile_sharing.py](../src/migrations/0008_add_profile_sharing.py) | Adds the opt-in profile-sharing preference. |
| [src/migrations/0009_remove_suggestions.py](../src/migrations/0009_remove_suggestions.py) | Drops the suggestion and suggestion-follower tables. |
| [src/migrations/0010_index_analytics_created_at.py](../src/migrations/0010_index_analytics_created_at.py) | Indexes analytics creation time for retention. |
| [src/migrations/0011_add_alert_notifications.py](../src/migrations/0011_add_alert_notifications.py) | Adds alert notification markers and the Night Market alert preference. |
| [src/migrations/0012_add_dev_notices.py](../src/migrations/0012_add_dev_notices.py) | Adds maintenance state, announcements, and per-user read state. |
| [src/migrations/0013_add_user_locale.py](../src/migrations/0013_add_user_locale.py) | Stores each user's Discord locale for localized background messages. |
| [src/migrations/0014_add_moderation.py](../src/migrations/0014_add_moderation.py) | Adds moderation state and retained ban and unban history. |
| [src/migrations/0015_add_moderation_patterns.py](../src/migrations/0015_add_moderation_patterns.py) | Adds custom regex ban rules and retained history. |
| [src/migrations/0016_add_shop_stats.py](../src/migrations/0016_add_shop_stats.py) | Adds deduplicated storefront observations and learned skin prices. |
| [src/migrations/0017_generalize_item_prices.py](../src/migrations/0017_generalize_item_prices.py) | Generalizes the learned price table for skins and non-skin bundle items. |
| [src/migrations/0018_add_expiry_notice_sent.py](../src/migrations/0018_add_expiry_notice_sent.py) | Tracks successful session expiry notices per Riot account. |
| [src/migrations/0019_add_alert_all_accounts.py](../src/migrations/0019_add_alert_all_accounts.py) | Adds the opt-in default for creating alerts across linked accounts. |
| [src/migrations/0020_sync_model_options.py](../src/migrations/0020_sync_model_options.py) | Records the existing analytics index and item price metadata in migration state without changing the database schema. |
| [src/models/__init__.py](../src/models/__init__.py) | Re-exports model classes for application code. |
| [src/models/entities.py](../src/models/entities.py) | Defines ORM records and uniqueness constraints. |
| [src/services/__init__.py](../src/services/__init__.py) | Defines the service package. |
| [src/services/accounts.py](../src/services/accounts.py) | Owns user preferences, account selection, and transactional account-data deletion. |
| [src/services/alerts.py](../src/services/alerts.py) | Owns alert persistence, pagination, matching, and bounded daily-alert orchestration. |
| [src/services/analytics.py](../src/services/analytics.py) | Records successful command use, computes scoped aggregate statistics, and prunes expired analytics. |
| [src/services/auth.py](../src/services/auth.py) | Owns Riot OAuth, credential refresh, entitlement repair, and account linking. |
| [src/services/catalog.py](../src/services/catalog.py) | Loads, searches, refreshes, and caches skin, weapon, bundle, accessory, mission, and game metadata (maps, ranks, seasons), applies observed prices to catalog items, and persists learned prices in the snapshot. |
| [src/services/crosshair.py](../src/services/crosshair.py) | Fetches, decodes, encodes, and caches a user's crosshair profiles. |
| [src/services/crosshair_render.py](../src/services/crosshair_render.py) | Renders crosshair share codes to PNG locally with Pillow. |
| [src/services/crypto.py](../src/services/crypto.py) | Encrypts and decrypts stored Riot credentials with Fernet. |
| [src/services/dev_notices.py](../src/services/dev_notices.py) | Caches maintenance and announcement state and gates or delivers notices around interactions. |
| [src/services/emojis.py](../src/services/emojis.py) | Caches application emojis and creates missing ones from packaged assets. |
| [src/services/gameplay.py](../src/services/gameplay.py) | Normalizes VALORANT battlepass, mission, and matchmaking-penalty data. |
| [src/services/matches.py](../src/services/matches.py) | Fetches recent match identifiers, reduces finished matches, and caches them by match ID. |
| [src/services/moderation.py](../src/services/moderation.py) | Caches active user and server bans and custom regex rules and records retained ban and unban history. |
| [src/services/profile.py](../src/services/profile.py) | Fetches and caches a linked account's identity, rank, win rate, and level. |
| [src/services/quotas.py](../src/services/quotas.py) | Enforces in-memory sliding-window quotas for command usage, completed logins, failed login attempts, and user-initiated storefront fetches. |
| [src/services/http.py](../src/services/http.py) | Provides shared Riot HTTP requests, URL redaction, and rate-limit handling. |
| [src/services/riot_values.py](../src/services/riot_values.py) | Shares numeric and identifier parsing for Riot and VALORANT-API values. |
| [src/services/shop.py](../src/services/shop.py) | Retrieves and normalizes account-scoped skin, bundle, accessory, Night Market, and wallet data and records storefront observations. |
| [src/services/shop_stats.py](../src/services/shop_stats.py) | Persists deduplicated storefront offer observations and learned standard prices for skins and bundle items and prunes expired observations. |
| [src/services/topgg.py](../src/services/topgg.py) | Posts optional guild and shard counts to top.gg when a token is configured. |
| [src/services/valorant_status.py](../src/services/valorant_status.py) | Fetches, parses, and briefly caches Riot's public VALORANT status feed. |
| [src/views/__init__.py](../src/views/__init__.py) | Re-exports common timestamps and persistent interactive controls. |
| [src/views/components.py](../src/views/components.py) | Implements restart-safe, owner-restricted buttons and select menus. |
| [src/views/notices.py](../src/views/notices.py) | Delivers pending dev announcements after an interaction callback. |
| [src/views/shop.py](../src/views/shop.py) | Shares shop cards, account/skin selectors, and Night Market presentation between commands and background notifications. |
| [src/views/ui.py](../src/views/ui.py) | Shares embed, link-button, view, error, translation, skin-video, and privacy-aware account-name helpers. |
| [src/views/video_menus.py](../src/views/video_menus.py) | Runs the two-step level/chroma video menus shared by the shop and loadout commands and holds their action and message-key configuration. |

## Tests

| File | Coverage |
| --- | --- |
| [tests/conftest.py](../tests/conftest.py) | Shared SQLite setup, isolated PostgreSQL schemas, and database-cache cleanup between backends. |
| [tests/helpers.py](../tests/helpers.py) | Shared synthetic tokens and localized Discord interaction helpers. |
| [tests/test_account_commands.py](../tests/test_account_commands.py) | Account switching, pagination, and privacy-safe command responses. |
| [tests/test_accounts_service.py](../tests/test_accounts_service.py) | Account selection, preferences, deletion/relinking races, and ownership invariants. |
| [tests/test_alert_commands.py](../tests/test_alert_commands.py) | Owner-restricted alert commands and selectors. |
| [tests/test_alert_pagination.py](../tests/test_alert_pagination.py) | Alert ordering, page wrapping, and records removed during pagination. |
| [tests/test_alerts_service.py](../tests/test_alerts_service.py) | Alert ownership, bounded queries, batching, delivery order, and failure handling. |
| [tests/test_analytics.py](../tests/test_analytics.py) | Command analytics scope, DM context, tie-breaking, empty results, and retention. |
| [tests/test_auth.py](../tests/test_auth.py) | Nonce-bound login, refresh races, token validation, and PostgreSQL row-lock protection. |
| [tests/test_bot.py](../tests/test_bot.py) | Bot lifecycle, resources, and the complete registered-command contract. |
| [tests/test_cache_expiry.py](../tests/test_cache_expiry.py) | Expiry and release of idle login, storefront, and accessory state. |
| [tests/test_catalog.py](../tests/test_catalog.py) | Catalog validation, persistence, refresh price preservation, localization, and search. |
| [tests/test_components.py](../tests/test_components.py) | Persistent component reconstruction and ownership checks. |
| [tests/test_config.py](../tests/test_config.py) | Configuration validation and safe errors for invalid values. |
| [tests/test_crosshair_commands.py](../tests/test_crosshair_commands.py) | Crosshair profile selection, ownership rechecks, privacy, and service error mapping. |
| [tests/test_crosshair_render.py](../tests/test_crosshair_render.py) | Share-code encoding and pixel-exact local crosshair rendering. |
| [tests/test_crosshair_service.py](../tests/test_crosshair_service.py) | Player-preferences decoding, profile encoding, caching, and service errors. |
| [tests/test_crypto.py](../tests/test_crypto.py) | Authenticated encryption round trips and mismatched-key rejection. |
| [tests/test_data_deletion.py](../tests/test_data_deletion.py) | Transactional deletion, pending-login cancellation, and analytics behavior after deletion. |
| [tests/test_dev_commands.py](../tests/test_dev_commands.py) | Owner-only maintenance, announcement, cache-refresh, and inspect commands. |
| [tests/test_dev_interactions.py](../tests/test_dev_interactions.py) | Maintenance gates and announcement delivery for controls, views, and modals. |
| [tests/test_dev_notices.py](../tests/test_dev_notices.py) | Maintenance persistence, newest-only announcement delivery, and read state. |
| [tests/test_emojis.py](../tests/test_emojis.py) | Application emoji transport failures, per-emoji cooldown, and text fallbacks. |
| [tests/test_gameplay.py](../tests/test_gameplay.py) | Validated battlepass, mission, reward, and penalty service results. |
| [tests/test_gameplay_commands.py](../tests/test_gameplay_commands.py) | Gameplay response rendering and progress bars. |
| [tests/test_health.py](../tests/test_health.py) | Freshness, failed/stopped/overdue jobs, cancellation, and dependency-health recovery. |
| [tests/test_http.py](../tests/test_http.py) | Cooldowns, concurrent rate limits, Retry-After parsing, decoding failures, and URL privacy. |
| [tests/test_jobs.py](../tests/test_jobs.py) | Background retry behavior, delivery ordering, presence rotation, retention jobs, and awaited shutdown. |
| [tests/test_localization.py](../tests/test_localization.py) | Translated command/response contracts and catalog validation. |
| [tests/test_migration.py](../tests/test_migration.py) | Migration/model parity and database initialization behavior. |
| [tests/test_models.py](../tests/test_models.py) | ORM cascade and uniqueness constraints. |
| [tests/test_matches_service.py](../tests/test_matches_service.py) | Match-history parsing, per-player reduction, and match-ID caching. |
| [tests/test_moderation.py](../tests/test_moderation.py) | User and server ban state, custom regex rules, retained history, startup loading, and deletion independence. |
| [tests/test_profile_command.py](../tests/test_profile_command.py) | Profile card rendering, privacy, and service error mapping. |
| [tests/test_profile_service.py](../tests/test_profile_service.py) | Profile parsing, caching, and service errors. |
| [tests/test_quota.py](../tests/test_quota.py) | Sliding-window command, login, and storefront quota limits, peeks, and cache-miss charging. |
| [tests/test_monitoring.py](../tests/test_monitoring.py) | Operational log labels/colors, privacy filtering, and bounded/retryable Discord log delivery. |
| [tests/test_penalties.py](../tests/test_penalties.py) | Private matchmaking-penalties command output, privacy, pagination, and account ownership. |
| [tests/test_public_account_responses.py](../tests/test_public_account_responses.py) | Public account replies use the current privacy state after every preparation wait. |
| [tests/test_shard_status_service.py](../tests/test_shard_status_service.py) | Reuse and replacement of saved shard-status messages. |
| [tests/test_shop_commands.py](../tests/test_shop_commands.py) | Daily/accessory/featured/Night Market rendering, selectors, and private errors. |
| [tests/test_shop_service.py](../tests/test_shop_service.py) | Storefront and wallet validation, caching, expiry, concurrent requests, price snapshot persistence, and stats failure isolation. |
| [tests/test_shop_stats.py](../tests/test_shop_stats.py) | Storefront observation deduplication, English skin names, Night Market completeness, bundle item prices, price persistence, and retention pruning. |
| [tests/test_recovery.py](../tests/test_recovery.py) | PostgreSQL read-only restore verification, key rejection, and migration-history checks. |
| [tests/test_status_commands.py](../tests/test_status_commands.py) | Region selection, rendering, and error handling for `/status`. |
| [tests/test_topgg.py](../tests/test_topgg.py) | Optional top.gg vote links and stats posting. |
| [tests/test_valorant_status.py](../tests/test_valorant_status.py) | Status feed parsing, cache expiry, and failure handling. |
