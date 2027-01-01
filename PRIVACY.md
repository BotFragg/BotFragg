# Privacy Policy

**Last updated:** December 19, 2026

This policy describes data handled by BotFragg when you use its Discord bot
features. BotFragg is an independent project and is not affiliated with Riot
Games. Data is stored by the operator of the BotFragg instance you use, so
hosting, database access, and retention settings depend on that operator.

## Data BotFragg processes

BotFragg processes the following information to provide its features:

- **Discord identifiers:** your Discord user ID, and where relevant guild and
  channel IDs. These associate a Discord user with their BotFragg records and
  support operational command logs and configured monitoring.
- **Riot account information:** Riot PUUID, in-game name and tag, region, and
  the encrypted session credential payload needed to retrieve account data.
- **Preferences and account state:** selected account, saved Discord locale
  for background direct messages, daily shop DM setting, Night Market alert
  setting, default account selection for new skin alerts, whether an expiry
  reminder was sent for each account, in-game-name visibility setting,
  shop-sharing setting, profile-sharing setting, and preference and account
  timestamps.
- **Alerts:** the skin identifier and creation time for each alert, plus the
  live offer-window expiry recorded per account and skin so the same offer is
  not notified twice.
- **Storefront insight records:** when BotFragg fetches a linked account's
  storefront, it records a one-way HMAC of the Riot PUUID, whether an offer was
  from the daily shop or Night Market, the skin identifier and English name,
  the offer identifier, region, shop-window expiry time, observation time, and
  observed standard and discounted VP prices and discount percent. These
  records support aggregate shop and Night Market insights and do not include
  Discord IDs, usernames, or raw Riot PUUIDs. BotFragg also stores the latest
  observed standard price for each skin and non-skin bundle item, including
  player cards, sprays, gun buddies, titles, and flex items.
- **Operational command logs:** command name, Discord user ID, guild ID and
  channel ID when available, and the time the command ran. These are retained
  for the operator's configured `ANALYTICS_RETENTION_DAYS` window, 90 days by
  default. Command option values are not included.
- **Operational logs:** BotFragg writes operational logs for commands,
  component and modal actions, account links, switches, logouts, and data
  deletion, alert changes, shop cache hits and misses, catalog and price
  updates, moderation and operator actions, and background jobs. Logs may
  include Discord display names, usernames, user IDs, guild names, guild IDs,
  channel names, and channel IDs. They can also include Riot usernames, PUUIDs,
  regions, account references, action details such as moderation reasons and
  custom rule text, timestamps, counts, and error tracebacks. BotFragg filters
  credentials, tokens, authorization codes, callback query values, and secret
  webhook values before writing operational logs. They are written to the
  console with colored level labels and, when configured, to application log
  channels. Operational logs follow the operator's log retention and are not
  removed by `/deletedata`.
- **Operator notices:** published announcement text, its creator ID and
  creation time, each user's announcement read marker and read time, and the
  maintenance mode state with its optional reason, updating operator ID, and
  update time.
- **Moderation records:** when an operator bans or unbans a Discord user or
  server, BotFragg stores the target type, the Discord user or server ID, the
  ban or unban action, the operator's Discord user ID, an optional reason, and
  the time of the change. When an operator adds or removes a custom regex rule,
  BotFragg stores the rule text, its active state, the operator's Discord user
  ID, an optional reason, and the time of the change. These records are
  operational audit history.
- **Operational records:** where configured, BotFragg stores the channel and
  message IDs of its shard-status message. Optional Discord logs may include
  guild or shard information described below.

BotFragg processes slash-command interactions and the values you submit to
those commands, including in DMs. It does not request Discord's privileged
Message Content intent or process ordinary message text.

## Riot sign-in and VALORANT data

When you use `/login`, sign-in takes place on Riot's website. BotFragg does not
ask you to type your Riot password into Discord. You return a Riot redirect
URL through an ephemeral Discord form; BotFragg processes its authorization
code, exchanges it with Riot, and stores the resulting session credentials
encrypted with the operator's Fernet `TOKEN_ENCRYPTION_KEY`.

BotFragg sends the necessary Riot session credentials and account identifiers
to Riot authentication and VALORANT endpoints to retrieve your store, wallet,
mission, battlepass, crosshair, rank, account level, recent match information,
and equipped cosmetics. Crosshair profiles are decoded in memory, cached for up to five
minutes, and never written to BotFragg's database. Profile data is cached in
memory for five minutes and finished match summaries, which include other
players' combat statistics, for the lifetime of the process; neither is written
to BotFragg's database. It also requests public game catalog and version data
from [VALORANT-API.com](https://valorant-api.com/). Those external services
handle requests under their own terms and privacy practices.

## Discord messages and optional integrations

BotFragg sends command responses and alert DMs through Discord.

Commands that do not reply privately post their response in the current
channel, where anyone who can read that channel can see it. Those responses
can show your Riot ID, store offers, wallet balances, battlepass progress,
profile, loadout, linked account list, or other account details. Account
login, logout, deletion, alerts, settings, missions, penalties, crosshair
viewing, and vote commands reply privately.

`/crosshair view` replies privately. If you choose Share and confirm, BotFragg
posts the selected crosshair's profile name, export code, and rendered image to
the current channel with your Discord display name. Anyone who can read that
channel can see the post.

`/profile` and `/loadout` reply in the channel where they are used, so anyone
who can read that channel can see the profile rank, level, equipped title, and
recent-match summary, or the equipped skins, variants, gun buddies, and player
card they show. The hide-name setting masks your Riot ID with asterisks in
public responses, and `/accounts` replies privately when hide-name is enabled.

By default, others cannot view your profile or use `/shop` with your account.
Enabling profile sharing or shop sharing in `/settings` lets anyone run
`/profile` or `/shop` with your user and see the same profile card or daily
storefront. Both settings are off until you turn them on, and turning them off
again takes effect immediately. Profile data is read from the same shared
in-memory cache regardless of who asks, so a profile viewed by many people
does not cause extra Riot requests.

Operators may enable additional destinations:

- **Guild join and leave logs** can include the server name and ID, owner ID,
  creation time, member count, text and voice channel counts, server icon, and
  BotFragg's current server count.
- **Application log channels** receive plain-text operational log lines after
  BotFragg filters credentials and secret tokens. These lines may include the
  Discord and Riot names and identifiers described above.
- **top.gg statistics:** when `TOPGG_TOKEN` is configured, BotFragg posts its
  guild count and shard count to top.gg every 30 minutes. The request includes
  the bot's Discord ID but no user or Riot account identifiers.
- **Shard status messages:** when `SHARD_STATUS_CHANNEL_ID` is configured,
  BotFragg posts and updates a message in that channel with each shard's ID,
  latency, and server count, plus a timestamp and any omitted shard range.

Discord and any configured monitoring or logging service apply their own
policies and retention controls to information they receive.

## Storage, retention, and deletion

The operator stores BotFragg records in the configured SQLite or PostgreSQL
database. Operational command logs are deleted automatically after the
operator-configured `ANALYTICS_RETENTION_DAYS` window, 90 days by default.
Account, alert, and preference records are kept until you remove them or the
operator's retention policy removes them.

- `/logout` removes stored Riot credentials for an account. It keeps the linked
  account record, alerts, preferences, and operational command logs.
- `/deletedata confirm:True` deletes your linked accounts and encrypted
  credentials, alerts, preferences, and announcement read state from
  BotFragg's database. It does not remove operational command logs, moderation
  records, operator announcement and maintenance records, storefront insight
  records, or learned item prices.

Command logs are operational and security records used to investigate abuse and
keep the service healthy. They are not removed by `/deletedata` and expire with
the configured retention window.

Moderation records are also operational audit history. `/deletedata` removes
your account data but does not remove moderation records, and `/dev unban`
restores access without deleting them. Moderation records are retained until an
operator removes them by hand. Storefront insight records use a pseudonymous
account key and are automatically pruned after the operator-configured
`SHOP_STATS_RETENTION_DAYS` window, 365 days by default. Learned item prices do
not contain an account key and remain until changed or removed by an operator.

Announcement text, maintenance reasons, and the operator IDs attached to
announcements, maintenance updates, and moderation records are retained as
audit history until an operator removes them.

Deleting data from BotFragg does not delete crosshair cards you shared to a
channel, operational logs already written to the console or configured logging
channels, or telemetry already received by Discord. Those copies follow the
relevant service's or operator's retention and deletion controls.
Operator-managed backups may also retain records until those backups expire.

## Your choices and privacy requests

Use `/settings` to control daily shop DMs, in-game-name visibility, and whether
other users may view your shop. Use `/logout` to remove account credentials or
`/deletedata confirm:True` to remove your BotFragg records. For a privacy
question or a request about data that the commands do not remove, contact the
team through the [BotFragg support server](https://botfragg.imkks.fyi/support).

## Security

Riot session credentials are encrypted at rest using the operator's Fernet
key. Operators should restrict access to the database, encryption key,
backups, log destinations, and monitoring service. BotFragg's logging filters
reduce exposure of sensitive values, but users should never submit passwords,
verification codes, recovery codes, or session tokens in support posts.

## Changes to this policy

This policy may be updated when BotFragg's data handling changes. The current
version is maintained in this repository.
