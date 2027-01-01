<p align="center">
  <img src="assets/botfragg-logo.png" alt="BotFragg logo" width="96">
</p>

<h1 align="center">BotFragg</h1>

<p align="center">
  Your VALORANT store, account stats, and skin alerts, right inside Discord.
</p>

<p align="center">
  <a href="https://botfragg.imkks.fyi/">Website</a>
  &nbsp;·&nbsp;
  <a href="https://botfragg.imkks.fyi/invite">Invite the bot</a>
  &nbsp;·&nbsp;
  <a href="https://botfragg.imkks.fyi/support">Support server</a>
  &nbsp;·&nbsp;
  <a href="docs/api-reference.md">Documentation</a>
  &nbsp;·&nbsp;
  <a href="CHANGELOG.md">Changelog</a>
</p>

<p align="center">
  <img src="assets/botfragg-banner.png" alt="BotFragg displaying the featured bundle, daily shop, and Night Market" width="100%">
</p>

## Overview

BotFragg brings your VALORANT store and account information into Discord. Link one or more Riot accounts to browse your daily shop, featured bundle, and Night Market, check your balances and battlepass progress, view and share your in-game crosshairs, and receive private alerts when a skin you want appears in your shop.

Riot credentials are encrypted at rest, and you can delete your account data at any time. Operational command logs and moderation audit records are retained as described in the [Privacy Policy](PRIVACY.md).

## Features

- **Store access:** View your daily weapon and accessory shops, the featured bundle, and the Night Market.
- **Account insights:** Check VALORANT Points, Radianite Points, Kingdom Credits, battlepass progress, matchmaking penalties, competitive rank, account level, and recent matches.
- **Crosshairs:** View your saved crosshair profiles, copy their export codes, and share one to a channel.
- **Private alerts:** Get daily shop updates and skin alerts delivered by direct message.
- **Multiple accounts:** Link several Riot accounts and switch between them.
- **Privacy controls:** Hide your in-game name and permanently delete your account data.
- **Interactive interface:** Navigate your shop with interactive controls and skin tier emojis.

## Commands

| Category  | Commands                                                                                                                |
| --------- | ----------------------------------------------------------------------------------------------------------------------- |
| Account   | `/login`, `/logout`, `/deletedata`, `/account`, `/accounts`                                                             |
| VALORANT  | `/shop`, `/bundles`, `/nightmarket`, `/balance`, `/battlepass`, `/missions`, `/penalties`, `/crosshair view`, `/status`, `/profile [user]`, `/loadout` |
| Alerts    | `/alert`, `/alerts`, `/testalerts`                                                                                      |
| Settings  | `/settings view`, `/settings set`                                                                                       |
| Community | `/help`, `/ping`, `/botinfo`, `/links`, `/donate`                                                                        |

> `/dev` is the owner-only operational command group.

`/alert` uses your selected Riot account by default. Choose an account or
**All accounts** for a single alert without switching accounts. In
`/settings view`, you can make **All accounts** the default for new alerts.
This covers the accounts linked when you create the alert. Existing alerts
stay unchanged and can be managed individually in `/alerts`.

Skin alerts for your linked accounts arrive together in one DM, with up to
ten matches per message. Each match shows the account name. Its removal
button only removes the alert for that account. Daily shop DMs stay separate.

## Getting Started

[Add BotFragg to your server](https://botfragg.imkks.fyi/invite). Join the [support server](https://botfragg.imkks.fyi/support) for help and announcements.

## Self-Hosting

You can run your own instance of BotFragg. Each instance requires its own Discord application, bot token, and Fernet encryption key.

### Prerequisites

- Python 3.14
- [uv](https://docs.astral.sh/uv/)
- PostgreSQL (required for production; development uses SQLite by default)
- Docker and Docker Compose (optional, for containerized deployment)

### 1. Create a Discord application

The invite link above installs the hosted BotFragg bot. To run your own instance:

1. Create an application and bot in the [Discord Developer Portal](https://discord.com/developers/applications).
2. Copy the bot token and client ID.
3. In the OAuth2 URL Generator, select the `bot` and `applications.commands` scopes.
4. Grant the following permissions: **View Channels**, **Send Messages**, **Embed Links**, and **Read Message History**.

Administrator permission is not required.

### 2. Run locally

1. Copy the example environment file and set `DISCORD_TOKEN` in `.env`:

   ```sh
   cp .env.example .env
   ```

   On Windows PowerShell:

   ```powershell
   Copy-Item .env.example .env
   ```

2. Install the locked dependencies:

   ```sh
   uv sync --all-groups --frozen
   ```

3. Generate a Fernet key and save it as `TOKEN_ENCRYPTION_KEY` in `.env`:

   ```sh
   uv run python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
   ```

4. Set `APP_ENV=development` in `.env`, apply pending migrations, then start the bot.

   ```sh
   uv run migrate
   uv run botfragg
   ```

When `DATABASE_URL` is unset in development, BotFragg uses SQLite.

After editing models, run `uv run makemigrations` (optionally with
`--name add_my_field`). Review the generated file in `src/migrations/` before
applying it with `uv run migrate`. The native Tortoise CLI also reads the
project configuration, so `uv run tortoise history` lists applied migrations
and `uv run tortoise heads` shows the latest migrations on disk.

Before upgrading an existing deployment, back up the database as described in
the [upgrade notes](docs/operations.md#upgrade-notes). Run `uv run migrate --dry-run`
to preview pending migrations without applying them.

If the preview lists `0001_initial` for a database that already has BotFragg
tables, check `uv run tortoise history`. Development startup can create tables
without recording migrations. Only use `uv run migrate models <migration> --fake`
after a backup and verification that the database already matches that migration.
This records the history through the named migration without running its SQL.

Use `uv run rollback --dry-run` to preview the last applied migration.
`uv run rollback` undoes **one migration**. Back up first, since reversing a
migration can drop columns or tables and their data.

### 3. Deploy with Docker Compose

1. In `.env`, set `APP_ENV=production`, `DISCORD_TOKEN`, `TOKEN_ENCRYPTION_KEY`, and `DATABASE_URL`. The database URL must point to a PostgreSQL instance reachable from the bot container.
2. Build and start the service:

   ```sh
   docker compose up -d --build
   ```

The Compose service runs database migrations before starting the bot. The
default Compose services do not provision the bot's PostgreSQL database, so you
must supply your own instance. The optional `test-db` profile is only for the
test suite.

### Prebuilt container image

GitHub Actions publishes the [BotFragg container package](https://github.com/BotFragg/BotFragg/pkgs/container/botfragg) after CI passes on tags matching `v*`. The `latest` tag tracks the newest version tag, and version and commit SHA tags are also available.

```sh
docker pull ghcr.io/botfragg/botfragg:latest
```

## Configuration

All supported settings are documented in [`.env.example`](.env.example). A typical production setup requires:

| Variable               | Description                                         |
| ---------------------- | --------------------------------------------------- |
| `DISCORD_TOKEN`        | Token for your Discord bot application              |
| `TOKEN_ENCRYPTION_KEY` | Fernet key used to encrypt Riot credentials         |
| `APP_ENV`              | Set to `production` for deployment                  |
| `DATABASE_URL`         | PostgreSQL connection URL (required in production)  |
| `ALERT_TIME_UTC`       | UTC time at which daily shop alerts are sent        |

Optional settings:

- `SUPPORT_URL` shows your support server in the `/links` command and in ban and
  unban notices. Leave it unset to omit those links. The official server is at
  <https://botfragg.imkks.fyi/support>.
- `VOTE_URL` enables `/vote` and the vote buttons in `/help`, `/links`, and
  the guild join card.
- `TOPGG_TOKEN` posts the server and shard counts to top.gg every 30 minutes.
  Leave it unset to disable posting.
- `WEBSITE_URL` overrides the Website button in the `/links` command. It defaults
  to <https://botfragg.imkks.fyi/>.

Keep your `.env` file private and never commit it to version control.

## Privacy and Security

BotFragg encrypts Riot credentials and does not store ordinary conversation messages. It processes slash commands and the values you submit to them, including in DMs. You can remove your account data at any time with `/deletedata confirm:True`; operational command logs, moderation audit records, and storefront observations are retained as described in the [Privacy Policy](PRIVACY.md).

Before using the bot, please review the [Privacy Policy](PRIVACY.md) and [Terms of Service](tos.md). To report a vulnerability, see the [Security Policy](SECURITY.md).

## Documentation

- [API reference](docs/api-reference.md)
- [Repository file guide](docs/code-reference.md)
- [Operational health, recovery, and performance](docs/operations.md)
- [Contributing guide](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Changelog](CHANGELOG.md)

## Contributing

Contributions are welcome. Please read the [contributing guide](CONTRIBUTING.md) before opening an issue or pull request.

## Disclaimer

BotFragg isn't endorsed by Riot Games and doesn't reflect the views or opinions of Riot Games or anyone officially involved in producing or managing Riot Games properties. Riot Games and all associated properties are trademarks or registered trademarks of Riot Games, Inc.

## License

BotFragg is released under the [GNU GPLv3](LICENSE).
