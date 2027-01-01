error-command-quota = You are using BotFragg too quickly. Try again { $timestamp }.
error-command-failed = I couldn’t finish that request. Please try again.
error-unexpected-failure = { error-command-failed }

    _My dev says it works on their machine. Lucky machine._
error-bot-starting = I’m still starting up. Give me a moment and try again.
error-not-registered = Use `/login` to connect your Riot account first.
error-account-unavailable = This account is no longer available.
error-riot-auth-temporarily-unavailable = Riot authentication is currently unavailable. Please try again later.
error-riot-login-expired = Your Riot session expired. Use `/login` to sign back in.
error-riot-services-unavailable = Riot services are currently unavailable. Please try again later.

    _Does Riot give its own servers AFK penalties?_

common-direct-message = Direct message
common-next = Next
common-no = No
common-none-listed = None listed
common-not-specified = Not specified
common-page-of = Page { $page } of { $pages }
common-previous = Previous
common-type = Type
common-unavailable = Unavailable
common-unknown = Unknown
common-xp = XP
common-yes = Yes

account-already-selected = **{ $username }** is already your active account.
account-no-username = [No username]
account-not-found = I couldn’t find that account in your linked accounts.
account-switched = You’re now using **{ $number }. { $username }**.
accounts-entry = { $number }. { $username }
accounts-none-left = You have no linked accounts.
accounts-page = Page { $page }/{ $pages }
accounts-page-invalid = Invalid page.
accounts-title = Your linked accounts

component-button-other-owner = Only the person who ran the command can use this button. Run it yourself to get your own.
component-button-unavailable = This button is no longer available.
component-select-other-owner = This menu belongs to someone else. Run the command to open your own.
component-select-unavailable = This menu is no longer available.

command-account-name = account
command-account-description = Switch your active VALORANT account
command-accounts-name = accounts
command-accounts-description = View your linked VALORANT accounts
command-alert-name = alert
command-alert-description = Receive a DM when a skin appears in your shop
command-alerts-name = alerts
command-alerts-description = View and manage your skin alerts
command-balance-name = balance
command-balance-description = View your VP, Radianite, and Kingdom Credits
command-battlepass-name = battlepass
command-battlepass-description = View your battlepass progress
command-botinfo-name = botinfo
command-botinfo-description = View information about BotFragg
command-bundles-name = bundles
command-bundles-description = View bundles currently featured in the store
command-deletedata-name = deletedata
command-deletedata-description = Permanently delete your BotFragg data
command-donate-name = donate
command-donate-description = Help keep BotFragg free for everyone
command-help-name = help
command-help-description = View available BotFragg commands
command-links-name = links
command-links-description = View official BotFragg links
command-login-name = login
command-login-description = Connect your Riot account
command-logout-name = logout
command-logout-description = Remove your login while keeping alerts and settings
command-missions-name = missions
command-missions-description = View your daily and weekly missions
command-nightmarket-name = nightmarket
command-nightmarket-description = View your Night Market, when available
command-penalties-name = penalties
command-penalties-description = View your matchmaking penalties
command-ping-name = ping
command-ping-description = View BotFragg's current latency
command-settings-name = settings
command-settings-description = View or change your settings
command-settings-set-name = set
command-settings-set-description = Change a setting
command-settings-view-name = view
command-settings-view-description = View your current settings
command-shop-name = shop
command-shop-description = View your daily shop
command-testalerts-name = testalerts
command-testalerts-description = Verify that alert DMs can be delivered
command-vote-name = vote
command-vote-description = Vote for BotFragg on top.gg

option-account-account-name = account
option-alert-account-name = account
option-alert-account-description = Choose one account or all accounts. Leave blank to use your settings.
option-account-account-description = Linked VALORANT account to switch to
option-alert-skin-name = skin
option-alert-skin-description = Skin to receive an alert for
option-logout-account-name = account
option-logout-account-description = Linked VALORANT account to log out from
option-deletedata-confirm-name = confirm
option-deletedata-confirm-description = Confirm permanent deletion of your data
option-settings-set-setting-name = setting
option-settings-set-setting-description = Setting to change
option-shop-user-name = user
option-shop-user-description = User whose shared shop to view

ping-title = 🏓 Pong
ping-websocket-latency = Websocket latency
ping-database-latency = Database latency

join-title = Thanks for adding BotFragg!
join-intro = Hey, glad to have you here.
join-pitch = Check your VALORANT shop, switch between linked accounts, and get a DM when a skin you're waiting for shows up — all without leaving Discord.
join-setup = Link your Riot account once with { $login }, and you're set.
join-commands = **Here's what you can do:**
    { $login } — Connect your Riot account
    { $account } — Switch between linked accounts
    { $shop } — See what's in your shop today
    { $alert } — Get a DM when a skin you're waiting for appears
join-help = { $help } shows every command.
join-feedback = Questions, feedback, or a bug? The [support server]({ $support }) is the place.
join-vote = Vote for BotFragg on top.gg to help more players find it.
join-donate = If you'd like to support the project, { $donate } keeps development going.
join-star = And if BotFragg has been useful, a ⭐ on [GitHub]({ $github }) would mean a lot — it helps more VALORANT players find it.
join-thanks = Thanks for giving it a try. Good luck with your shop! ❤️
join-github-button = GitHub

botinfo-title = About { $name }
botinfo-description = BotFragg is a VALORANT companion for viewing your shop, balance, battlepass progress, and alerts.
botinfo-recent-commits = Recent commits
botinfo-commits-unavailable = Commit history is currently unavailable.
botinfo-no-commits = No commits found.
botinfo-commit = Commit
botinfo-commit-date = { $timestamp }
botinfo-community = Community
botinfo-servers = **Servers:** { $count }
botinfo-registered-users = **Registered users:** { $count }
botinfo-members = **Members:** { $count }
botinfo-channels = **Channels:** { $count }
botinfo-commands = **Commands:** { $count }
botinfo-software = Software
botinfo-source-lines = **Source lines:** { $count }
botinfo-python = **Python:** { $version }
botinfo-discord-py = **discord.py:** { $version }
botinfo-process = Process
botinfo-os = **OS:** { $name }
botinfo-bot-uptime = **Bot uptime:** { $timestamp }
botinfo-system-uptime = **System uptime:** { $timestamp }
botinfo-process-cpu = **Process CPU:** { $value }{ $unit }
botinfo-memory = **Memory:** { $value }{ $unit }

help-title = BotFragg Help
help-intro = All commands are available as slash commands (`/`).
help-command-entry = { $command } — { $description }
help-category-commands = { $category } Commands
help-category-misc = Miscellaneous
help-category-valorant = VALORANT
links-title = 🔗 Links
links-description = Use the buttons below to access BotFragg resources.
donate-title = 💜 Support BotFragg
donate-description = BotFragg is free and open source. If you’d like to help with development, pick a way to support the project below.
donate-kofi-button = Ko-fi
donate-github-button = GitHub Sponsors
link-invite = Invite BotFragg
link-support = Support server
link-vote = Vote for BotFragg
vote-description = Vote every 12 hours to help more players find BotFragg.
vote-not-configured = Voting is not configured for this bot.
link-website = Website
link-github = GitHub repository

staff-owner-only = This command is restricted to the bot owner.

moderation-banned = You are banned from using BotFragg. Contact the bot owner if you believe this is a mistake.
moderation-unbanned = You are no longer banned from using BotFragg.

dev-announcement-published = Announcement **{ $id }** published.
dev-announcement-read = Got it! I’ve marked this as read.
dev-announcement-read-button = Mark as read
dev-announcement-title = News from BotFragg
dev-ban-already = **{ $type }** `{ $id }` is already banned. Bans recorded: **{ $count }**.
dev-ban-owner = Bot owners cannot be banned.
dev-ban-custom-already = Custom pattern `{ $pattern }` is already banned.
dev-ban-custom-invalid = That is not a valid custom regex.
dev-ban-custom-success = Custom pattern `{ $pattern }` is now banned.
dev-ban-success = **{ $type }** `{ $id }` is now banned. Bans recorded: **{ $count }**.
dev-inspect-id-invalid = That ID is not a valid Discord ID.
dev-inspect-server-missing = BotFragg cannot see that server.
dev-inspect-user-missing = BotFragg cannot find that user.
dev-maintenance-description = I’m down for maintenance. Please try again in a little while.
dev-maintenance-disabled = Maintenance mode is now **disabled**.
dev-maintenance-enabled = Maintenance mode is now **enabled**.
dev-dm-failed = The user could not be notified by DM.
dev-dm-status = Direct message
dev-maintenance-reason = Reason
dev-maintenance-title = Down for maintenance
dev-sync-complete = Refreshed { $skins } skins and { $bundles } bundles, cleared { $accounts } cached shop accounts in { $seconds }s.
dev-unban-not-banned = **{ $type }** `{ $id }` is not banned.
dev-unban-custom-not-banned = Custom pattern `{ $pattern }` is not banned.
dev-unban-custom-success = Custom pattern `{ $pattern }` is no longer banned.
dev-unban-success = **{ $type }** `{ $id }` is no longer banned. Bans recorded: **{ $count }**.
dev-write-failed = The change could not be saved. Please try again.

alert-already-exists = You already have an alert for **{ $skin }**.
alert-created = I’ll let you know when **{ $skin }** shows up.
alert-control-invalid = This alert control is invalid.
alert-no-longer-exists = This alert no longer exists.
alert-page-invalid = This alert page is invalid.
alert-removed = I removed the alert for **{ $skin }** from the account below.
alert-that-skin = this skin
alert-unknown-skin = Unknown skin
alert-skin-not-found = I couldn’t find that skin. Try picking one from the suggestions.
alert-skin-no-longer-in-catalog = This skin is no longer available.
alert-test-message = Test alert · **{ $username }** · **{ $skin }**
    Daily shop refreshes { $timestamp }
alerts-empty = You have no active alerts.
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = All accounts
setting-alert-all-accounts = Set new skin alerts for all linked accounts by default
settings-toggle-placeholder = Choose a setting to change
daily-shop-disable-button = Disable daily shop DMs
daily-shop-disabled = I’ll stop sending daily shop DMs. Your skin alerts haven’t changed.
alerts-title = Your Alerts
alerts-remove-button = Remove alert
alerts-credentials-expired = Your Riot session expired. Sign back in to each account below so I can check your shop and send alerts again.
test-alerts-generic-message = Test alert delivered! My aim’s better in DMs.
test-alerts-dm-failed = I couldn’t send you a DM. Check your Discord privacy settings and try again.
test-alerts-sent = I sent you a test DM. Check your inbox!

alert-notification = **{ $skin }** is in **{ $username }**’s daily shop! The shop refreshes { $timestamp }.
alert-notification-night-market = **{ $skin }** is in **{ $username }**’s Night Market! The offer ends { $timestamp }.

login-modal-title = Complete Riot login
login-modal-label = Login URL
login-modal-placeholder = Paste the URL from your browser
login-instructions-title = Log in to Riot
login-instructions = Link your Riot account so I can show you your shop, balance, and battle pass progress and send you skin alerts.
login-instructions-step-1 = **1.** Select **Log in to Riot** and sign in on Riot’s website.
login-instructions-step-2 = **2.** If you see a blank page or an error after signing in, that’s expected. Leave the tab open.
login-instructions-step-3 = **3.** Copy the full URL from your browser’s address bar.
login-instructions-step-4 = **4.** Come back here, select **Paste URL**, and paste the link to finish signing in.
login-security-notice = Paste the URL only in the login form. Never share your password or verification codes.
login-source-notice = BotFragg is open source: [BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) - see [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md) for how your data is handled. If BotFragg is useful to you, consider starring the repo.
login-button = Log in to Riot
login-paste-button = Paste URL
login-open-shop-button = Open my shop
login-account-limit = A maximum of { $max_accounts } accounts is allowed.
login-account-already-linked = This Riot account is already linked to another Discord user.
login-code-missing = I couldn’t find the login code. Copy the full URL from your browser’s address bar and try again.
login-attempt-expired = That sign-in link expired. Use `/login` to get a new one.
login-code-rejected = Riot didn’t accept that code. It may have expired or been used already. Start again with `/login`.
login-nonce-mismatch = That link doesn’t match this login attempt. Use `/login` to start again.
login-token-no-account = Riot did not return an account identifier.
login-account-details-unavailable = I can’t get your account details from Riot right now. Please try again later.
login-account-details-missing = I couldn’t load your Riot account details. Please try signing in again.
login-failed = I couldn’t sign you in. Use `/login` to try again.
login-success = You’re signed in as **{ $username }**.

logout-account-not-found = I couldn’t find that account in your linked accounts.
logout-success = Logged out of **{ $username }**. Your alerts and settings have been kept.
deletedata-confirm-required = Set **confirm** to **True** to permanently delete your data.
deletedata-no-data = There is no BotFragg data to delete. Operational command logs are retained for up to { $days } days. Moderation records, if any, are retained until an operator removes them.
deletedata-success = Your account data has been permanently deleted. Operational command logs are retained for up to { $days } days. Moderation records, if any, are retained until an operator removes them.

battlepass-summary = **{ $act }** ends { $timestamp }
battlepass-current-act = Current act
battlepass-current-tier = Current Tier
battlepass-next-reward = Next Reward
battlepass-completed = Battle pass complete! You’ve unlocked a well-earned break.
battlepass-unknown-reward = Unknown reward
battlepass-radianite = Radianite
battlepass-reward-type-skin = Weapon skin
battlepass-reward-type-buddy = Gun buddy
battlepass-reward-type-player-card = Player card
battlepass-reward-type-spray = Spray
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = Currency
battlepass-reward-type-finished = Complete
battlepass-reward-type-unknown = Unknown
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = Your Missions
missions-empty = You have no active missions.
missions-group-expires = { $kind } · Expires { $timestamp }
mission-group-daily = Daily missions
mission-group-weekly = Weekly missions
mission-group-other = Missions
missions-details-unavailable = Mission details unavailable
mission-default = Mission
missions-xp = { $xp } XP
missions-xp-unavailable = XP unavailable
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = Progress unavailable

penalties-title = Matchmaking Penalties
penalties-empty = No penalties were found for **{ $player }**.
penalties-account = Account: **{ $player }**
penalties-expires = **Expires:** { $expiry }
penalties-games-remaining = **Games remaining:** { $games }
penalties-platform-scope = **Applies to:** { $scope }
penalties-all-platforms = All platforms
penalties-effects = **Effects:** { $effects }
penalties-warning = **Warning:** { $warning }
penalties-warning-tier = Tier { $tier }
penalties-unknown-infraction = Unknown infraction
penalties-page-invalid = This penalty page is invalid.
penalties-effect-delayed-penalty = Delayed penalty
penalties-effect-game-ban = Game ban
penalties-effect-queue-delay = Queue delay
penalties-effect-queue-restriction = Queue restriction
penalties-effect-ranked-rating-penalty = Ranked rating penalty
penalties-effect-riot-restriction = Riot restriction
penalties-effect-riot-notification = Riot notification
penalties-effect-xp-multiplier = XP multiplier
penalties-effect-premier-restriction = Premier restriction
penalties-effect-warning = Warning

settings-view-title = Your settings
settings-view-description = Pick a setting below to turn it on or off.
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    Choose Yes to turn this on or No to turn it off.
settings-updated = Saved! **{ $setting }** → **{ $value }**
settings-unknown-setting = Unknown setting.
setting-daily-shop = Send my daily shop by DM
setting-hide-ign = Hide my in-game name
setting-night-market-alerts = Alert me when a skin on my list appears in my Night Market
setting-share-shop = Let others view my shop with /shop

shop-user-not-sharing = This user is not registered or has not shared their shop.
shop-daily-header = Daily shop for **{ $username }** (refreshes { $timestamp })
shop-night-market-header = Night Market for **{ $username }** (ends { $timestamp })
shop-night-market-summary = Total savings: { $currency } **{ $total }** · Best discount: **{ $percent }%**
shop-accessory-header = Accessory shop for **{ $username }** (refreshes { $timestamp })
shop-night-market-button = Night Market
shop-featured-bundles-button = Featured Bundles
shop-accessory-button = Accessory shop
shop-skin-button = Skin shop
shop-account-select-placeholder = Switch account
shop-skin-select-placeholder = Select a skin to view its videos
shop-available-until = Offer ends { $timestamp }
shop-price-unavailable = Price unavailable
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = Featured bundle
shop-control-invalid = This control is invalid.
shop-bundle-selection-invalid = This bundle is no longer available. Run `/bundles` again.
shop-featured-bundle-unavailable = This bundle is no longer available.
shop-skin-selection-invalid = This skin is no longer available. Run `/shop` again.
shop-skin-unavailable = This skin is no longer available. Run `/shop` again.
shop-video-selection-invalid = This video is no longer available. Run `/shop` again.
skin-video-unavailable = This video is no longer available.
skin-no-variants = No level or chroma videos are available for this skin.
skin-variant-select-placeholder = Select a level or chroma
skin-variant-prompt = Select a level or chroma video for { $skin }.
shop-account-selection-invalid = This account selection is invalid.
shop-night-market-none = **No Night Market is currently available.**
shop-accessory-all-owned = No accessories are available right now.
skin-level = Level
skin-chroma = Chroma

bundles-currently-featured = Bundles currently featured in the store.
bundles-title = Featured Bundles
bundles-none-featured = No bundles are currently featured.
bundles-select-placeholder = Select a bundle
bundles-price = Bundle price: { $price }
bundles-omitted = { $count ->
    [one] 1 additional bundle is not shown.
   *[other] { $count } additional bundles are not shown.
}
bundles-unmatched-items = { $count ->
    [one] 1 bundle item could not be identified.
   *[other] { $count } bundle items could not be identified.
}
bundles-hidden-items = { $count ->
    [one] 1 additional bundle item is not shown due to Discord's size limits.
   *[other] { $count } additional bundle items are not shown due to Discord's size limits.
}

balance-summary = Your balance
balance-vp = VALORANT Points
balance-rp = Radianite Points
balance-kc = Kingdom Credits

command-status-name = status
command-status-description = Show the VALORANT service status for a region
option-status-region-name = region
option-status-region-description = Region to check (defaults to your account's region)
status-title = VALORANT status — { $region }
status-all-clear = No active incidents or maintenance have been reported.
status-more = { $count ->
    [one] 1 more entry is not shown.
   *[other] { $count } more entries are not shown.
}

command-crosshair-name = crosshair
command-crosshair-description = View and copy your in-game crosshairs
command-crosshair-view-name = view
command-crosshair-view-description = Show your crosshair profile, export code, and preview
crosshair-title = Crosshair — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = Choose a crosshair profile
crosshair-current-profile = Current profile
crosshair-more-profiles = { $count ->
    [one] 1 more profile isn’t shown
    *[other] { $count } more profiles aren’t shown
}
crosshair-unavailable = Your crosshair settings could not be loaded. Try again later.

crosshair-share-button = Share
crosshair-refresh-button = Refresh
crosshair-share-preview-description = Here’s what I’ll post in this channel if you choose **Post**.
crosshair-share-post = Post
crosshair-share-cancel = Cancel
crosshair-share-success = Crosshair shared.
crosshair-share-cancelled = Cancelled. I didn’t post your crosshair.
crosshair-share-guild-only = Crosshairs can only be shared in a server channel.
crosshair-share-no-permission = BotFragg cannot post images in this channel.
crosshair-share-cooldown = { $seconds ->
    [one] You can share again in { $seconds } second.
    *[other] You can share again in { $seconds } seconds.
}
crosshair-share-failed = I couldn’t share your crosshair. Please try again.
crosshair-public-footer = Shared by { $user }

command-profile-name = profile
command-profile-description = View a VALORANT profile
profile-unranked = Unranked
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = Peak { $rank }
profile-level = Level { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = Recent competitive matches
profile-no-matches = No recent matches
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = Competitive

option-profile-user-name = user
option-profile-user-description = User whose profile to view
profile-user-not-sharing = That user does not share their profile.
profile-user-login-expired = That player needs to sign back in to Riot before I can show their profile.
profile-user-not-registered = That user has not linked a Riot account.
setting-share-profile = Let others view my profile with /profile
profile-cooldown = { $seconds ->
    [one] Wait { $seconds } second before checking another profile.
    *[other] Wait { $seconds } seconds before checking another profile.
}

command-loadout-name = loadout
command-loadout-description = View your equipped VALORANT skins
loadout-group-sidearms = Sidearms
loadout-group-smgs-shotguns = SMGs & Shotguns
loadout-group-rifles = Rifles
loadout-group-snipers-heavy = Snipers & Heavy
loadout-group-melee = Melee
loadout-group-other = Other
loadout-empty = No themed skins equipped
loadout-video-placeholder = Inspect an equipped skin
loadout-video-selection-invalid = That video is no longer available. Use `/loadout` to pick another one.
