# Changelog

## [2.3.0](https://github.com/BotFragg/BotFragg/compare/v2.2.0...v2.3.0) (2027-01-01)


### Added

* **accounts:** switch linked accounts from the accounts dropdown ([42dd1d8](https://github.com/BotFragg/BotFragg/commit/42dd1d871ec90e1a48f40e47b92b3a66406a53b7))
* **alerts:** group skin matches across accounts in one DM ([8ff01bb](https://github.com/BotFragg/BotFragg/commit/8ff01bb03b4d914a710976c470032216465d4449))
* **alerts:** show the linked account on each alert in /alerts ([816098c](https://github.com/BotFragg/BotFragg/commit/816098c893f28ca5fb35973317f496be2ea26ff5))
* **alerts:** target one or all linked accounts with a saved default ([3e78d6c](https://github.com/BotFragg/BotFragg/commit/3e78d6ca4f5f9f90cddf1b41c6373bcead672999))
* **cli:** add a single-step migration rollback with preview ([5bc2ac8](https://github.com/BotFragg/BotFragg/commit/5bc2ac813ad324f8db8004376d3218303ef6c442))
* **cli:** expose Tortoise migration generation and application through uv ([aba4e1a](https://github.com/BotFragg/BotFragg/commit/aba4e1aea58e118cf62c7a4a744cf779ca8b04e2))
* **errors:** add localized punchlines after bot and Riot failures ([4c07e98](https://github.com/BotFragg/BotFragg/commit/4c07e982f1215c1305dc25be40bf76e03939ffa7))
* **i18n:** add light humor to test DMs and battle pass completion ([dc1527e](https://github.com/BotFragg/BotFragg/commit/dc1527ed8943c93bcfc272f76fabb6479fa43c96))
* **i18n:** clarify sharing and notification controls ([2a932c1](https://github.com/BotFragg/BotFragg/commit/2a932c171cf5abc1336f8c43e5dc5268dee66cac))
* **i18n:** clarify sign-in and linked account replies ([7f4a7f7](https://github.com/BotFragg/BotFragg/commit/7f4a7f77b45e2d2166655a094786b22885e7721a))
* **i18n:** localize donation and voting prompts ([b1f4b1f](https://github.com/BotFragg/BotFragg/commit/b1f4b1fb410cb1d62438aa1f106a1885615ad8ab))
* **i18n:** localize rate limits and clarify interaction errors ([b581430](https://github.com/BotFragg/BotFragg/commit/b581430f4f9826ef17634fc2aaee96d36bccb345))
* **i18n:** personalize shop and alert replies across locales ([b4d95da](https://github.com/BotFragg/BotFragg/commit/b4d95da20c798cc421ff97da92911ce400426d1f))
* **i18n:** translate maintenance and announcement notices for players ([37ef64a](https://github.com/BotFragg/BotFragg/commit/37ef64a1fec0567ffe31992b6fb5ea980dac4b36))
* **settings:** toggle preferences directly from the settings menu ([c8dfca9](https://github.com/BotFragg/BotFragg/commit/c8dfca999c6e073977adfa4f0e24ece3562b61b9))
* **shop:** let users disable daily shop DMs from the message ([17442f0](https://github.com/BotFragg/BotFragg/commit/17442f0c75c37b20abe976ac7af631dd71a6c0f3))


### Fixed

* **auth:** send one expiry reminder per session and skip expired accounts ([d1b9e5a](https://github.com/BotFragg/BotFragg/commit/d1b9e5ab3b30496c33474acd42e05fbe2cea980e))
* **i18n:** correct localized command hints and sharing prompts ([d0532e6](https://github.com/BotFragg/BotFragg/commit/d0532e66bf7edce039e7e111f9c875ca9c50c7c7))
* **i18n:** handle singular and plural cooldowns and profile counts ([be67bd0](https://github.com/BotFragg/BotFragg/commit/be67bd01fd19f47b53f4cbc203d4cf7652ab914a))
* **i18n:** restore mission and battle pass progress formatting ([9739f02](https://github.com/BotFragg/BotFragg/commit/9739f024bf13e93ba78774001bce398f3fefe765))
* **logging:** improve console and Discord log output ([0c24425](https://github.com/BotFragg/BotFragg/commit/0c244259907d3d79ec8ad16f1373f0aeab539034))
* **migrations:** align model defaults and record existing index metadata ([779ed64](https://github.com/BotFragg/BotFragg/commit/779ed64d41d18e45019ea98b0956fc592b3251b5))
* **shop:** deduplicate observations from fresh daily lookups ([265f0d7](https://github.com/BotFragg/BotFragg/commit/265f0d76e138a211dea895584f603b862f0fa9b8))

## [2.2.0](https://github.com/BotFragg/BotFragg/compare/v2.1.0...v2.2.0) (2026-12-19)


### Added

* **accounts:** mask hidden Riot IDs and escape displayed names ([75bbb94](https://github.com/BotFragg/BotFragg/commit/75bbb94b72598dd94d2e6b52c7a3aae09510aa16))
* **alerts:** localize background DMs and polish alert UX ([5967c91](https://github.com/BotFragg/BotFragg/commit/5967c91e5ecf48ad1394c93deaace0c2dbc3bfab))
* **auth:** reuse login URLs for ten minutes ([d6c3a31](https://github.com/BotFragg/BotFragg/commit/d6c3a31bcf6b9933bafb35db7031d357c36b1c36))
* **config:** lower default linked account limit to 5 ([e915979](https://github.com/BotFragg/BotFragg/commit/e91597998448935b9c2d2161a3a52d06a845a45f))
* **dev:** add dev notice persistence ([3d091e5](https://github.com/BotFragg/BotFragg/commit/3d091e55b883d6d76e2bacea83d3e4b49b52bfae))
* **dev:** add owner-only dev commands ([a472b49](https://github.com/BotFragg/BotFragg/commit/a472b49a9219ef3736bc4976f7f64253b78c0b56))
* **dev:** add the dev notices service and command gate ([6be9bab](https://github.com/BotFragg/BotFragg/commit/6be9bab48ad038a822c99831d957d00a4685e442))
* **dev:** gate components, views, and modals ([a331bb6](https://github.com/BotFragg/BotFragg/commit/a331bb6da669bff5eccee57c27c5053ff6d151b0))
* **dev:** localize dev notice messages ([84e45a6](https://github.com/BotFragg/BotFragg/commit/84e45a6d7fc6e1fd102e83683c3eabf26bcfec0e))
* **events:** add a welcome card for new guilds ([4080bf8](https://github.com/BotFragg/BotFragg/commit/4080bf8368fe4e46e70388752b9058cdd399ff01))
* **i18n:** add quota, moderation, and retention strings ([a506321](https://github.com/BotFragg/BotFragg/commit/a506321cb9e12bd1446a5235b0bb5cda42929d10))
* **i18n:** localize moderation notices ([e88478a](https://github.com/BotFragg/BotFragg/commit/e88478a1ed70e5ca440a5721e978c5184761c15d))
* **i18n:** translate the new login and Night Market strings ([8820932](https://github.com/BotFragg/BotFragg/commit/882093265456af0ef906529a890f15dc22412113))
* **i18n:** translate the top.gg vote strings ([7727006](https://github.com/BotFragg/BotFragg/commit/772700657138951281714c21bb71a03c793438e0))
* **links:** add the project website button ([882c662](https://github.com/BotFragg/BotFragg/commit/882c6629c2e8f80ab68aa6ab18ff3b17fd9d32e0))
* **links:** use the fixed bot invite URL ([decf4c5](https://github.com/BotFragg/BotFragg/commit/decf4c5035cce7cb414afc2b39c9345fc5162699))
* **logging:** unify colored operational logging ([8af1c1c](https://github.com/BotFragg/BotFragg/commit/8af1c1ca4b33eae6e793549db0462e605967e398))
* **login:** add one-tap recovery to expired session DMs ([b1a3717](https://github.com/BotFragg/BotFragg/commit/b1a3717682f722e9aee2a253aaf54c46d0e6e366))
* **moderation:** add ban and unban notifications ([b65fbc2](https://github.com/BotFragg/BotFragg/commit/b65fbc2a44a97692351a504982fb3857dcb9aa3a))
* **moderation:** add custom regex ban rules ([5ed337f](https://github.com/BotFragg/BotFragg/commit/5ed337f0272d33ac87f8519aafca86ce3a81f212))
* **moderation:** add user and server bans with audit history ([1c89f2c](https://github.com/BotFragg/BotFragg/commit/1c89f2cb5577b9b4da785c4e417d51a374c2f9a1))
* **prices:** track and persist all storefront item prices ([573e843](https://github.com/BotFragg/BotFragg/commit/573e843aadcc506efed9d4cf23df124e68e17562))
* **privacy:** retain command analytics after account deletion ([14f0150](https://github.com/BotFragg/BotFragg/commit/14f0150750e6d4ea9679aa94659239719d2d9e8f))
* **quotas:** enforce per-user command usage limits ([3bd8794](https://github.com/BotFragg/BotFragg/commit/3bd87945dba0a1860160db64af58b857dd4d5a38))
* **quotas:** limit completed logins and storefront misses ([57e5694](https://github.com/BotFragg/BotFragg/commit/57e56945ec452a4df16a485c18c9d50784b2fb64))
* **quotas:** tighten login command rate limits ([13a738f](https://github.com/BotFragg/BotFragg/commit/13a738f7a9c0755d92b7e97b0670895465ed90d3))
* **shop:** add store shortcuts to daily shop DMs ([dcf5dc0](https://github.com/BotFragg/BotFragg/commit/dcf5dc0637cdda3ae2cee5e7071ba564b463a101))
* **shop:** record storefront insights and prices ([1a5fa3b](https://github.com/BotFragg/BotFragg/commit/1a5fa3bdb87e6259bec06d58460193b768dc0638))
* **topgg:** add vote links and optional stats posting ([20fcc2e](https://github.com/BotFragg/BotFragg/commit/20fcc2ef22cc9a6763b11ea63f0d6a6b15696f39))
* **ux:** open the shop after login and summarize Night Market savings ([f2d79cc](https://github.com/BotFragg/BotFragg/commit/f2d79ccc1a24f5602a9a7d7337c142f49771fe1d))


### Fixed

* **auth:** count only active logins toward account limit ([722599a](https://github.com/BotFragg/BotFragg/commit/722599a0808da494ff5466a8feaa4aa52436a85b))
* **dev:** log commands before delivering announcements ([16ab064](https://github.com/BotFragg/BotFragg/commit/16ab064abf6e1bc391bc7e373c98b528b3d9ba75))
* **i18n:** clarify expired-session and accessory messages ([ed7988d](https://github.com/BotFragg/BotFragg/commit/ed7988d50851abe7a32119711276dbfae4e0be9c))
* **localization:** avoid deprecated Fluent resource loader ([104cbc4](https://github.com/BotFragg/BotFragg/commit/104cbc4d28c57160ece6dc9639a93576f5d89b8f))


### Changed

* satisfy ty and strict Ruff checks ([29ade2a](https://github.com/BotFragg/BotFragg/commit/29ade2a4220ced8dd7187b763ed95d1cf31775a4))
* **shop:** extract storefront and accessory card helpers ([fbcb6a4](https://github.com/BotFragg/BotFragg/commit/fbcb6a492f3d96b6706f97364844b31af8b88d59))

## [2.1.0](https://github.com/BotFragg/BotFragg/compare/v2.0.0...v2.1.0) (2026-11-16)


### Added

* add donate command ([3cf3e50](https://github.com/BotFragg/BotFragg/commit/3cf3e509c461af821ccabf6cfd0b5f5633cb9f94))
* alert on Night Market skins with deduplication ([5876ba5](https://github.com/BotFragg/BotFragg/commit/5876ba5a1b24beee241ac84c551e0c2184c1218c))
* rotate bot presence through shuffled status texts ([55592a2](https://github.com/BotFragg/BotFragg/commit/55592a2ec6eb0d58483a932b1d55accd96ece951))

## [2.0.0](https://github.com/BotFragg/BotFragg/compare/v1.3.0...v2.0.0) (2026-11-05)


### ⚠ BREAKING CHANGES

* /suggest and /suggestion are removed, and migration 0009 drops the suggestion and suggestionfollower tables. Operators must back up or export those tables before upgrading; see the upgrade notes in docs/operations.md.

### Added

* add /crosshair view with local rendering ([75355ca](https://github.com/BotFragg/BotFragg/commit/75355ca8a3c4f2ffe437cf542e8b8953afce67ba))
* add a crosshair refresh button and fix share races ([bddaee4](https://github.com/BotFragg/BotFragg/commit/bddaee407243eb2ae65a1a9b439fd98ebbf8efe6))
* add the /loadout command ([79efdce](https://github.com/BotFragg/BotFragg/commit/79efdce7bf10e7f1ab144efcb3e5f341d3f9a1f5))
* add the /profile command ([589eddf](https://github.com/BotFragg/BotFragg/commit/589eddf808847a6f543c843fdf7174fac93fdb09))
* add the /status command ([6a46da7](https://github.com/BotFragg/BotFragg/commit/6a46da7c18bfeb27f37fa40fcfb31cef69805f79))
* expire command analytics after a retention window ([63049b3](https://github.com/BotFragg/BotFragg/commit/63049b37c36500d4f98e867e6e91fef74dbe7529))
* **i18n:** add seven new Discord locale catalogs ([9de5978](https://github.com/BotFragg/BotFragg/commit/9de59780a24fac41f32fc06f5b4f706fc6487f20))
* share crosshairs publicly after confirmation ([dc63ce0](https://github.com/BotFragg/BotFragg/commit/dc63ce0b316c574fc040990e5763da009de8fa58))


### Fixed

* keep shared crosshair cards in English ([c6fa43f](https://github.com/BotFragg/BotFragg/commit/c6fa43f4bb215cc80ca48098d65623c2ef645540))
* send plain-text logs to the Discord log channel ([f5fd4b0](https://github.com/BotFragg/BotFragg/commit/f5fd4b0b513710d2effbc7d2d332816728b9fd0a))


### Changed

* remove GlitchTip and Sentry telemetry ([bdf22c0](https://github.com/BotFragg/BotFragg/commit/bdf22c0815b1e903c66c1201b87a59e28b0da94e))
* remove the suggestion commands ([8bc4ed7](https://github.com/BotFragg/BotFragg/commit/8bc4ed74e91ccfcaa1befe78bd1a0367f6664159))
* render plain-text log lines with categories ([4809014](https://github.com/BotFragg/BotFragg/commit/4809014a1c832e650401f1e5006ae476bf67424c))

## [1.3.0] - 2026-10-31

### Changed

- `/logout` now cancels a Riot login that is already in flight, so credentials submitted
  moments earlier cannot be stored after the command reports success.
- The Riot client-version and catalog refresh jobs are merged into one loop; the same
  upstream fetch now feeds both. `GAME_VERSION_INTERVAL_MINUTES` is removed — use
  `USER_AGENT_INTERVAL_MINUTES` to set the cadence.
- The inert `VERBOSE_LOGGING` setting is removed; the bot logs at `INFO`.
- `SHARD_COUNT` is limited to 1–1000 so a typo fails at startup instead of stalling shard
  launches.
- Account ownership columns are indexed, and command analytics ids are 64-bit, so
  lookups stay fast and the never-pruned table cannot overflow.
- Container images built for a version tag are smoke-tested before they are published.
- Container images are published for both `linux/amd64` and `linux/arm64`.
- Rolling migration 0006 back now refuses when analytics ids no longer fit in 32 bits
  instead of narrowing the column and breaking later inserts.

### Fixed

- A cached storefront is served while Riot authentication is unavailable instead of being
  discarded, and `/logout` drops the cached entry.
- Switching accounts on a Night Market view for an account without offers now reports that
  no Night Market is available instead of rendering an empty header.
- A suggestion review now confirms to the owner before notifying followers, so a large
  follower list no longer stalls or fails the confirmation.
- Shop prices and discounts use each locale's number formatting.
- A malformed `GLITCHTIP_DSN` logs a warning and disables error reporting instead of
  stopping the bot.
- `/testalerts` reports a failed DM when the connection drops instead of hanging.
- `/botinfo` retries a failed commit lookup after a minute instead of an hour.
- `/help` fetches the command list once per process instead of on every call.
- Alert pagination no longer skips an alert when another view removes one from an earlier
  page.
- Rolling migration 0005 back no longer republishes every user's shop.
- Suggestion review no longer DMs a follower who untracked or deleted their data mid-review.
- Concurrent daily-alert workers no longer lose delivery-failure counts.
- Shard webhook transport failures are logged instead of escaping the listener.
- Daily alert runs query accounts and alerts in batches, so a large opted-in user base no
  longer exceeds the database's parameter limit and stops the job.
- A malformed `GLITCHTIP_DSN` port disables error reporting instead of stopping the bot.
- `AUTO_REFRESH_TOKENS=false` is honoured when an account has a valid access token but no
  entitlement token.
- `/ping` reports the database as unavailable after a five-second probe instead of hanging.
- The health probe reports a closed gateway shard, so a disconnected bot no longer looks
  healthy.
- Accessory shop prices, wallet balances, and battlepass progress use the locale's number
  formatting.
- A Riot login outage is reported as temporarily unavailable instead of a rejected code.
- The shard-status message notes any shards hidden by Discord's 25-field limit.
- `/ping` reports an unreachable database as unavailable, not only a slow one.
- Submitting an older `/login` link no longer discards the current pending login.
- A failed daily alert run logs its error instead of only marking the job unhealthy.
- `/botinfo` caps its commit list below Discord's field limit and formats source lines
  and process numbers for the locale.
- A failed application-emoji fetch at startup is retried instead of disabling tier emojis
  until the next restart.
- Applying migration 0006 to a development database whose schema was generated from the
  models no longer fails with an "index already exists" error.

## [1.2.3] - 2026-10-22

### Changed

- Upgrade tzdata to 2026.5, python-dotenv to 1.2.4, and sentry-sdk to 2.72.0.
- Update the CI workflows to `actions/checkout` v7, `astral-sh/setup-uv` v7, `docker/build-push-action` v7, and `docker/login-action` v4.
- Upgrade ruff to 0.17.1 for development.

## [1.2.2] - 2026-10-22

### Security

- Upgrade aiohttp to 3.14.5, resolving eight security advisories that affect 3.14.3 and earlier, three of them high severity.

## [1.2.1] - 2026-10-22

### Security

- Upgrade certifi to 2026.10.19 so Sentry error reporting stops trusting the compromised eMudhra/emSign intermediate CA certificates.
- Build container images with uv 0.13.5 instead of 0.11.21 so dependency resolution rejects the compromised eMudhra/emSign intermediates.

### Changed

- Publish container images only for version tags matching `v*`. The `latest` tag now tracks the newest version tag instead of every push to `main`.

## [1.2.0] - 2026-10-10

### Added

- Localized commands, responses, and VALORANT catalog text with 25 Fluent catalogs and English fallback.
- Publish container images to GitHub Container Registry after CI passes on `main` and version tags.
- Add container health probes for Discord, the database, and background jobs, including daily shop and notification failures.
- Add a read-only backup recovery verifier, a disposable PostgreSQL benchmark, and an [operations guide](docs/operations.md).

### Changed

- Organize `/help` by command category and keep its links in dedicated controls.
- Share shop and Night Market presentation, separate service responsibilities, and organize regression tests by behavior.
- Require PostgreSQL migration, row-lock, and recovery checks in CI alongside application type checking.
- Remove unused settings and translation entries; exclude private notes, caches, bytecode, and build output from Git or release inputs as appropriate.

### Fixed

- Retry daily alert lookups after Riot rate limits and transient database errors without replaying delivered notifications; contain exhausted database retries without duplicating the next scheduled run.
- Keep unreadable stored credentials intact and isolate their failure to the affected account.
- Reject incomplete daily shop catalogs instead of caching empty or partial results.
- Retry saving rotated credentials before exchanging a refresh token again after a database failure.
- Prevent commands running during data deletion from recreating personal analytics, suggestions, or follows.
- Recheck account ownership, alert identity, and daily shop preferences after preparing notifications.
- Remove persistent component handlers when command extensions unload so they can reload cleanly.
- Report incomplete Night Market catalogs as unavailable and fetch them again after catalog recovery.
- Retry saving a shard-status message ID without posting a duplicate after a database failure.
- Honor privacy changes while preparing accounts, shops, balances, battlepass, and interactive responses; redact lists after a public defer and send hidden names privately when paging.
- Preserve newer login credentials during concurrent refreshes, allow re-login at the account limit, and show localized errors for malformed callback URLs.
- Reject stale account selections after deletion or relinking and handle accounts deleted during token refresh.
- Delete personal records without requiring a linked Riot account; cancel pending logins and prevent command analytics from recreating deleted records.
- Keep valid catalog data after malformed responses, failed saves, or cancelled refreshes; refresh buddy and accessory metadata when catalog versions change.
- Report unavailable or malformed accessory metadata as an error instead of claiming all accessories are owned.
- Validate nested login, token, shop, wallet, battlepass, and buddy data; keep temporary upstream failures retryable.
- Respect Night Market expiry, select the active battlepass act, and safely display empty shops or incomplete bundle data.
- Honor bounded `Retry-After` delays, including HTTP dates and malformed response bodies, and preserve the longest concurrent rate-limit cooldown.
- Back off repeated Riot accessory lookup, application emoji creation, and Discord delivery failures; resume failed suggestion deliveries without duplicate notices.
- Use the accessory store's expiry for its countdown and reject Night Market timers that are missing or incomplete.
- Recover daily alerts, catalog refreshes, and shard-status jobs after temporary HTTP, socket, timeout, or database failures.
- Report component and login-form failures privately, and send at most one expired-login notice per user per run.
- Notify suggestion authors when reviews overlap submission, show completed reviews privately when tracking, and bound review reasons before saving.
- Translate setting prompts and placeholders, correct account-limit instructions, and avoid suggestion command-name collisions in Greek, Hungarian, and Vietnamese.
- Split oversized Discord log records and expire abandoned login, shop, and idle lock state.

### Security

- Bind credential access, alert creation and delivery, and public account responses to the original account owner and creation time across deletion and relinking.
- Redact webhook tokens, interaction tokens, and OAuth values in logged URLs.
- Discard raw telemetry logging parameters and redact Discord delivery identifiers from logged URLs.
- Upgrade multidict to 6.9.1 to address CVE-2026-104874.

### Documentation

- Refresh setup, configuration, contributor, and API documentation; clarify that configured operator prefix commands can be processed in DMs.

## [1.1.0] - 2026-10-03

### Added

- Browse the featured VALORANT bundle and its available items.
- Check matchmaking penalties privately, with five records per page.
- Open skin and chroma videos from the shop.
- View the five latest public GitHub commits in `/botinfo` and find the repository in `/links`.

### Improved

- Show skin tier emojis alongside skin names in shops, alerts, and Night Market.
- Display Night Market discounts consistently when opened from the shop.
- Preserve Night Market controls when switching accounts.
- Expand `/botinfo` with community, software, and process details.
- Improve catalog refresh reliability, alert delivery, diagnostics, and `/userinfo` responsiveness.
- Improve Riot API error messages and currency formatting.

### Fixed

- Include timezone data required for Windows deployments.
- Use consistent BotFragg capitalization.

### Documentation

- Published the [Terms of Service](tos.md) and updated the [Privacy Policy](PRIVACY.md).
