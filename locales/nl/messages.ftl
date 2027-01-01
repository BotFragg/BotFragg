error-command-quota = Je hebt te veel opdrachten achter elkaar gebruikt. Probeer het { $timestamp } opnieuw.
error-command-failed = Ik kon je verzoek niet afronden. Probeer het nog eens.
error-unexpected-failure = { error-command-failed }

    _Mijn ontwikkelaar zegt dat het op zijn pc werkt. Die pc boft maar._
error-bot-starting = Ik ben nog aan het opstarten. Probeer het zo nog eens.
error-not-registered = Koppel eerst je Riot-account met `/inloggen`.
error-account-unavailable = Dit account is niet meer beschikbaar.
error-riot-auth-temporarily-unavailable = Riot-authenticatie is tijdelijk niet beschikbaar. Probeer het later opnieuw.
error-riot-login-expired = Je Riot-sessie is verlopen. Log opnieuw in met `/inloggen`.
error-riot-services-unavailable = Riot-services zijn momenteel niet beschikbaar. Probeer het later opnieuw.

    _Geeft Riot zijn eigen servers ook een straf als ze AFK zijn?_

common-direct-message = Privébericht
common-next = Volgende
common-no = Nee
common-none-listed = Geen items gevonden
common-not-specified = Niet opgegeven
common-page-of = Pagina { $page } van { $pages }
common-previous = Vorige
common-type = Type
common-unavailable = Niet beschikbaar
common-unknown = Onbekend
common-xp = XP
common-yes = Ja

account-already-selected = **{ $username }** is al je actieve account.
account-no-username = [Geen gebruikersnaam]
account-not-found = Ik zie dat account niet tussen je gekoppelde accounts.
account-switched = Je gebruikt nu **{ $number }. { $username }**.
accounts-entry = { $number }. { $username }
accounts-none-left = Je hebt geen gekoppelde accounts.
accounts-page = Pagina { $page }/{ $pages }
accounts-page-invalid = Deze pagina is ongeldig.
accounts-title = Je gekoppelde accounts

component-button-other-owner = Deze knop is van een andere gebruiker. Voer de opdracht zelf uit.
component-button-unavailable = Deze knop is niet meer beschikbaar.
component-select-other-owner = Dit menu is van een andere gebruiker.
component-select-unavailable = Dit menu is niet meer beschikbaar.

command-account-name = account-wisselen
command-account-description = Wijzig je actieve VALORANT-account
command-accounts-name = accounts
command-accounts-description = Bekijk je gekoppelde VALORANT-accounts
command-alert-name = waarschuwing
command-alert-description = Ontvang een privébericht wanneer een skin in je winkel verschijnt
command-alerts-name = meldingen
command-alerts-description = Bekijk en beheer je skinmeldingen
command-balance-name = saldo
command-balance-description = Bekijk je VP, Radianite en Kingdom Credits
command-battlepass-name = gevechtspas
command-battlepass-description = Bekijk je voortgang in de Battle Pass
command-botinfo-name = botinfo
command-botinfo-description = Bekijk informatie over BotFragg
command-bundles-name = bundels
command-bundles-description = Bekijk bundels die momenteel in de winkel uitgelicht zijn
command-deletedata-name = gegevens-wissen
command-deletedata-description = Verwijder je BotFragg-gegevens permanent
command-donate-description = Steun de ontwikkeling van BotFragg
command-help-name = help
command-help-description = Bekijk de beschikbare BotFragg-opdrachten
command-links-name = links
command-links-description = Bekijk de officiële links van BotFragg
command-login-name = inloggen
command-login-description = Koppel je Riot-account
command-logout-name = uitloggen
command-logout-description = Log uit zonder je meldingen en instellingen te verwijderen
command-missions-name = missies
command-missions-description = Bekijk je dagelijkse en wekelijkse missies
command-nightmarket-name = nachtmarkt
command-nightmarket-description = Bekijk je Nachtmarkt als deze beschikbaar is
command-penalties-name = straffen
command-penalties-description = Bekijk je matchmakingstraffen
command-ping-name = ping
command-ping-description = Bekijk de huidige latency van BotFragg
command-settings-name = instellingen
command-settings-description = Bekijk of wijzig je instellingen
command-settings-set-name = wijzigen
command-settings-set-description = Wijzig een instelling
command-settings-view-name = bekijken
command-settings-view-description = Bekijk je huidige instellingen
command-shop-name = winkel
command-shop-description = Bekijk je dagelijkse winkel
command-testalerts-name = test-meldingen
command-testalerts-description = Controleer of meldingen via privéberichten kunnen worden bezorgd

option-account-account-name = account
option-alert-account-name = account
option-alert-account-description = Kies één of alle accounts. Laat leeg om je instellingen te gebruiken.
option-account-account-description = Gekoppeld VALORANT-account waarnaar je wilt overschakelen
option-alert-skin-name = skin
option-alert-skin-description = Skin waarvoor je een melding wilt ontvangen
option-logout-account-name = account
option-logout-account-description = Gekoppeld VALORANT-account waarbij je wilt uitloggen
option-deletedata-confirm-name = bevestigen
option-deletedata-confirm-description = Bevestig dat je je gegevens permanent wilt verwijderen
option-settings-set-setting-name = instelling
option-settings-set-setting-description = Instelling die je wilt wijzigen
option-shop-user-name = gebruiker
option-shop-user-description = Gebruiker wiens gedeelde winkel je wilt bekijken

ping-title = 🏓 Pong
ping-websocket-latency = WebSocket-latency
ping-database-latency = Databaselatency

botinfo-title = Over { $name }
botinfo-description = BotFragg is een VALORANT-companion waarmee je je winkel, saldo, Battle Pass-voortgang en meldingen kunt bekijken.
botinfo-recent-commits = Recente commits
botinfo-commits-unavailable = De commitgeschiedenis is momenteel niet beschikbaar.
botinfo-no-commits = Geen commits gevonden.
botinfo-commit = Commit
botinfo-commit-date = { $timestamp }
botinfo-community = Community
botinfo-servers = **Servers:** { $count }
botinfo-registered-users = **Geregistreerde gebruikers:** { $count }
botinfo-members = **Leden:** { $count }
botinfo-channels = **Kanalen:** { $count }
botinfo-commands = **Opdrachten:** { $count }
botinfo-software = Software
botinfo-source-lines = **Broncoderegels:** { $count }
botinfo-python = **Python:** { $version }
botinfo-discord-py = **discord.py:** { $version }
botinfo-process = Proces
botinfo-os = **Besturingssysteem:** { $name }
botinfo-bot-uptime = **Uptime van de bot:** { $timestamp }
botinfo-system-uptime = **Uptime van het systeem:** { $timestamp }
botinfo-process-cpu = **CPU van het proces:** { $value }{ $unit }
botinfo-memory = **Geheugen:** { $value }{ $unit }

help-title = BotFragg-help
help-intro = Alle opdrachten zijn beschikbaar als slash-opdrachten (`/`).
help-command-entry = { $command } — { $description }
help-category-commands = { $category }-opdrachten
help-category-misc = Overig
help-category-valorant = VALORANT
links-title = 🔗 Links
links-description = Gebruik de knoppen hieronder om BotFragg-bronnen te openen.
donate-title = 💜 Steun BotFragg
donate-description = BotFragg is gratis en open source. Wil je helpen met de ontwikkeling? Kies hieronder hoe je wilt bijdragen.

link-invite = BotFragg uitnodigen
link-support = Supportserver
link-vote = Stem op BotFragg
link-website = Website
link-github = GitHub-repository

staff-owner-only = Deze opdracht is alleen beschikbaar voor de bot-eigenaar.

dev-maintenance-title = Onderhoud bezig
dev-maintenance-description = Ik ben even in onderhoud. Probeer het later nog eens.
dev-maintenance-reason = Reden
dev-announcement-title = Nieuws van BotFragg
dev-announcement-read-button = Markeren als gelezen
dev-announcement-read = Ik heb dit bericht als gelezen gemarkeerd.

alert-already-exists = Je hebt al een melding ingesteld voor **{ $skin }**.
alert-created = Ik laat het je weten zodra **{ $skin }** verschijnt.
alert-control-invalid = Deze meldingsbediening is ongeldig.
alert-no-longer-exists = Deze melding bestaat niet meer.
alert-page-invalid = Deze meldingenpagina is ongeldig.
alert-removed = Ik heb de melding voor **{ $skin }** uitgezet voor het account hieronder.
alert-that-skin = deze skin
alert-unknown-skin = Onbekende skin
alert-skin-not-found = Ik kan die skin niet vinden. Kies er een uit de suggesties.
alert-skin-no-longer-in-catalog = Deze skin is niet meer beschikbaar.
alert-test-message = Testmelding · **{ $username }** · **{ $skin }**
    Het aanbod verandert { $timestamp }
alerts-empty = Je hebt geen actieve meldingen.
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = Alle accounts
setting-alert-all-accounts = Stel nieuwe skinmeldingen standaard in voor al mijn gekoppelde accounts
settings-toggle-placeholder = Wat wil je aanpassen?
daily-shop-disable-button = Dagelijkse winkelberichten uitzetten
daily-shop-disabled = Ik stuur je geen dagelijkse winkelupdates meer. Je skinmeldingen blijven hetzelfde.
alerts-title = Je meldingen
alerts-remove-button = Melding verwijderen
alerts-credentials-expired = Je Riot-sessie is verlopen voor de accounts hieronder. Log bij elk account opnieuw in, dan kan ik de winkel weer bekijken en je meldingen sturen.
test-alerts-dm-failed = Ik kon je geen DM sturen. Controleer je privacyinstellingen in Discord en probeer het opnieuw.
test-alerts-sent = Ik heb je een testbericht gestuurd. Kijk even in je DM’s!
test-alerts-generic-message = Testbericht bezorgd! Blijkbaar mik ik beter in DM’s.

alert-notification = **{ $skin }** staat in de dagelijkse winkel van **{ $username }**! Het aanbod verandert { $timestamp }.

alert-notification-night-market = **{ $skin }** staat in de Nachtmarkt van **{ $username }**! De aanbieding verloopt { $timestamp }.

login-modal-title = Riot-aanmelding voltooien
login-modal-label = Aanmeldings-URL
login-modal-placeholder = Plak de URL uit je browser
login-instructions-title = Inloggen bij Riot
login-instructions = Koppel je Riot-account om je winkel, saldo, Battle Pass-voortgang en meldingen te bekijken.
login-instructions-step-1 = **1.** Kies **Inloggen bij Riot** en meld je aan op de website van Riot.
login-instructions-step-2 = **2.** Na het inloggen kan een lege pagina of foutmelding verschijnen. Dat is normaal. Laat het tabblad open.
login-instructions-step-3 = **3.** Kopieer de volledige URL uit de adresbalk van je browser.
login-instructions-step-4 = **4.** Kies **URL plakken** en plak de gekopieerde URL om de koppeling te voltooien.
login-security-notice = Plak alleen de URL. Deel nooit je wachtwoord of verificatiecodes.
login-source-notice = BotFragg is open source: [BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) - zie [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md) voor hoe je gegevens worden verwerkt. Als BotFragg nuttig voor je is, overweeg dan een ster aan de repository te geven.
login-button = Inloggen bij Riot
login-paste-button = URL plakken
login-open-shop-button = Mijn winkel openen
login-account-limit = Je kunt maximaal { $max_accounts } accounts koppelen.
login-account-already-linked = Dit Riot-account is al gekoppeld aan een andere Discord-gebruiker.
login-code-missing = Ik kan de inlogcode niet vinden. Kopieer de hele URL uit de adresbalk van je browser en probeer het opnieuw.
login-attempt-expired = Deze aanmeldingspoging is verlopen. Voer `/inloggen` uit om het opnieuw te proberen.
login-code-rejected = Riot heeft de aanmeldingscode afgewezen. Deze is mogelijk verlopen of al gebruikt.
login-nonce-mismatch = Het aanmeldingsantwoord hoort niet bij deze poging.
login-token-no-account = Riot heeft geen account-ID teruggegeven.
login-account-details-unavailable = De gegevens van je Riot-account zijn momenteel niet beschikbaar.
login-account-details-missing = De gegevens van je Riot-account konden niet worden geladen.
login-failed = Inloggen is niet gelukt. Probeer het opnieuw met `/inloggen`.
login-success = Je bent nu ingelogd als **{ $username }**.

logout-account-not-found = Ik zie dat account niet tussen je gekoppelde accounts.
logout-success = Je bent uitgelogd bij **{ $username }**. Je meldingen en instellingen zijn behouden.
deletedata-confirm-required = Stel **bevestigen** in op **Ja** om je gegevens permanent te verwijderen.
deletedata-no-data = Er zijn geen BotFragg-gegevens om te verwijderen. Operationele opdrachtlogboeken worden tot { $days } dagen bewaard. Moderatiegegevens, indien aanwezig, worden bewaard tot een operator ze verwijdert.
deletedata-success = Je accountgegevens zijn permanent verwijderd. Operationele opdrachtlogboeken worden tot { $days } dagen bewaard. Moderatiegegevens, indien aanwezig, worden bewaard tot een operator ze verwijdert.

battlepass-summary = **{ $act }** eindigt op { $timestamp }
battlepass-current-act = Huidige act
battlepass-current-tier = Huidig niveau
battlepass-next-reward = Volgende beloning
battlepass-completed = Battle Pass voltooid! Je hebt een welverdiende pauze vrijgespeeld.
battlepass-unknown-reward = Onbekende beloning
battlepass-radianite = Radianite
battlepass-reward-type-skin = Wapenskin
battlepass-reward-type-buddy = Wapenbuddy
battlepass-reward-type-player-card = Spelerskaart
battlepass-reward-type-spray = Spray
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = Valuta
battlepass-reward-type-finished = Voltooid
battlepass-reward-type-unknown = Onbekend
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = Je missies
missions-empty = Je hebt geen actieve missies.
missions-group-expires = { $kind } · Verloopt { $timestamp }
mission-group-daily = Dagelijkse missies
mission-group-weekly = Wekelijkse missies
mission-group-other = Missies
missions-details-unavailable = Missiedetails niet beschikbaar
mission-default = Missie
missions-xp = { $xp } XP
missions-xp-unavailable = XP niet beschikbaar
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = Voortgang niet beschikbaar

penalties-title = Matchmakingstraffen
penalties-empty = Er zijn geen straffen gevonden voor **{ $player }**.
penalties-account = Account: **{ $player }**
penalties-expires = **Verloopt:** { $expiry }
penalties-games-remaining = **Resterende wedstrijden:** { $games }
penalties-platform-scope = **Van toepassing op:** { $scope }
penalties-all-platforms = Alle platforms
penalties-effects = **Effecten:** { $effects }
penalties-warning = **Waarschuwing:** { $warning }
penalties-warning-tier = Niveau { $tier }
penalties-unknown-infraction = Onbekende overtreding
penalties-page-invalid = Deze straffenpagina is ongeldig.
penalties-effect-delayed-penalty = Uitgestelde straf
penalties-effect-game-ban = Spelverbanning
penalties-effect-queue-delay = Wachtrijvertraging
penalties-effect-queue-restriction = Wachtrijbeperking
penalties-effect-ranked-rating-penalty = Straf op de rangschikking
penalties-effect-riot-restriction = Riot-beperking
penalties-effect-riot-notification = Riot-melding
penalties-effect-xp-multiplier = XP-vermenigvuldiger
penalties-effect-premier-restriction = Premier-beperking
penalties-effect-warning = Waarschuwing

settings-view-title = Je instellingen
settings-view-description = Kies hieronder een instelling om die aan of uit te zetten.
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    Kies Ja om dit aan te zetten of Nee om dit uit te zetten.
settings-updated = Opgeslagen! **{ $setting }** → **{ $value }**
settings-unknown-setting = Onbekende instelling.
setting-daily-shop = Stuur me dagelijks het winkelaanbod in een DM
setting-hide-ign = Verberg mijn in-game naam
setting-night-market-alerts = Meld het als een skin van mijn lijst in de Nachtmarkt verschijnt
setting-share-shop = Laat anderen mijn winkel bekijken met /winkel

shop-user-not-sharing = Deze gebruiker is niet geregistreerd of heeft de winkel niet gedeeld.
shop-daily-header = Dagelijkse winkel van **{ $username }** (wordt vernieuwd om { $timestamp })
shop-night-market-header = Nachtmarkt van **{ $username }** (eindigt om { $timestamp })
shop-night-market-summary = Totale besparing: { $currency } **{ $total }** · Beste korting: **{ $percent }%**
shop-accessory-header = Accessoirewinkel van **{ $username }** (wordt vernieuwd om { $timestamp })
shop-night-market-button = Nachtmarkt
shop-featured-bundles-button = Uitgelichte bundels
shop-accessory-button = Accessoirewinkel
shop-skin-button = Skinwinkel
shop-account-select-placeholder = Account wisselen
shop-skin-select-placeholder = Selecteer een skin om de video's ervan te bekijken
shop-available-until = De aanbieding verloopt { $timestamp }
shop-price-unavailable = Prijs niet beschikbaar
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = Uitgelichte bundel
shop-control-invalid = Deze bediening is ongeldig.
shop-bundle-selection-invalid = Deze bundel is niet meer beschikbaar. Voer `/bundels` opnieuw uit.
shop-featured-bundle-unavailable = Deze bundel is niet meer beschikbaar.
shop-skin-selection-invalid = Deze skin is niet meer beschikbaar. Voer `/winkel` opnieuw uit.
shop-skin-unavailable = Deze skin is niet meer beschikbaar. Voer `/winkel` opnieuw uit.
shop-video-selection-invalid = Deze video is niet meer beschikbaar. Voer `/winkel` opnieuw uit.
skin-video-unavailable = Deze video is niet meer beschikbaar.
skin-no-variants = Er zijn geen niveau- of chromavideo's beschikbaar voor deze skin.
skin-variant-select-placeholder = Selecteer een niveau of chroma
skin-variant-prompt = Selecteer een niveau- of chromavideo voor { $skin }.
shop-account-selection-invalid = Deze accountselectie is ongeldig.
shop-night-market-none = **Er is momenteel geen Nachtmarkt beschikbaar.**
shop-accessory-all-owned = Er zijn momenteel geen accessoires beschikbaar.
skin-level = Niveau
skin-chroma = Chroma

bundles-currently-featured = Bundels die momenteel in de winkel uitgelicht zijn.
bundles-title = Uitgelichte bundels
bundles-none-featured = Er zijn momenteel geen uitgelichte bundels.
bundles-select-placeholder = Selecteer een bundel
bundles-price = Bundelprijs: { $price }
bundles-omitted = { $count ->
    [one] { $count } extra bundel wordt niet getoond.
   *[other] { $count } extra bundels worden niet getoond.
}
bundles-unmatched-items = { $count ->
    [one] { $count } item van de bundel kon niet worden geïdentificeerd.
   *[other] { $count } items van de bundel konden niet worden geïdentificeerd.
}
bundles-hidden-items = { $count ->
    [one] { $count } extra item van de bundel wordt vanwege de Discord-limieten niet getoond.
   *[other] { $count } extra items van de bundel worden vanwege de Discord-limieten niet getoond.
}

balance-summary = Je saldo
balance-vp = VALORANT-punten
balance-rp = Radianite-punten
balance-kc = Kingdom Credits

command-status-name = status
command-status-description = Toont de status van de VALORANT-diensten voor een regio
option-status-region-name = regio
option-status-region-description = Regio om te controleren (standaard die van je account)
status-title = VALORANT-status — { $region }
status-all-clear = Er zijn geen actieve incidenten of onderhoud gemeld.
status-more = { $count ->
    [one] 1 extra vermelding wordt niet getoond.
   *[other] { $count } extra vermeldingen worden niet getoond.
}

command-crosshair-name = vizier
command-crosshair-description = Bekijk en kopieer je crosshairs uit het spel
command-crosshair-view-name = bekijken
command-crosshair-view-description = Toont het crosshair-profiel, de exportcode en een voorbeeld
crosshair-title = Crosshair — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = Kies een crosshair-profiel
crosshair-current-profile = Huidig profiel
crosshair-more-profiles = { $count ->
    [one] 1 ander profiel wordt niet getoond
    *[other] { $count } andere profielen worden niet getoond
}
crosshair-unavailable = Je crosshair-instellingen konden niet worden geladen. Probeer het later opnieuw.
crosshair-share-button = Delen
crosshair-refresh-button = Vernieuwen
crosshair-share-preview-description = Dit is precies wat er in dit kanaal wordt geplaatst.
crosshair-share-post = Plaatsen
crosshair-share-cancel = Annuleren
crosshair-share-success = Crosshair gedeeld.
crosshair-share-cancelled = Delen geannuleerd.
crosshair-share-guild-only = Crosshairs kunnen alleen in een serverkanaal worden gedeeld.
crosshair-share-no-permission = BotFragg kan geen afbeeldingen in dit kanaal plaatsen.
crosshair-share-cooldown = { $seconds ->
    [one] Je kunt over { $seconds } seconde opnieuw delen.
    *[other] Je kunt over { $seconds } seconden opnieuw delen.
}
crosshair-share-failed = De crosshair kon niet worden gedeeld.

command-profile-name = profiel
command-profile-description = Toont een VALORANT-profiel
profile-unranked = Ongerangschikt
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = Hoogste { $rank }
profile-level = Niveau { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = Recente competitieve wedstrijden
profile-no-matches = Geen recente wedstrijden
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = Competitief

option-profile-user-name = gebruiker
option-profile-user-description = Gebruiker wiens profiel je wilt bekijken
profile-user-not-sharing = Die gebruiker deelt het profiel niet.
profile-user-login-expired = Die gebruiker moet zich opnieuw bij Riot aanmelden.
profile-user-not-registered = Die gebruiker heeft geen Riot-account gekoppeld.
setting-share-profile = Laat anderen mijn profiel bekijken met /profiel
profile-cooldown = { $seconds ->
    [one] Je kunt over { $seconds } seconde een ander profiel bekijken.
    *[other] Je kunt over { $seconds } seconden een ander profiel bekijken.
}

command-loadout-name = uitrusting
command-loadout-description = Toont je uitgeruste VALORANT-skins
loadout-group-sidearms = Pistolen
loadout-group-smgs-shotguns = MP's en hagelgeweren
loadout-group-rifles = Geweren
loadout-group-snipers-heavy = Sluipschutters en zware wapens
loadout-group-melee = Nabij gevecht
loadout-group-other = Overig
loadout-empty = Geen thematische skins uitgerust
loadout-video-placeholder = Bekijk een uitgeruste skin
loadout-video-selection-invalid = Deze video is niet meer beschikbaar. Kies een andere met `/uitrusting`.

# top.gg vote
command-vote-name = stem
command-vote-description = Stem op BotFragg op top.gg
vote-description = Stem elke 12 uur om meer spelers BotFragg te laten vinden.
vote-not-configured = Stemmen is niet ingesteld voor deze bot.
join-vote = Stem op BotFragg op top.gg om meer spelers hem te laten vinden.
moderation-unbanned = Je bent niet meer verbannen van BotFragg.
moderation-banned = Je bent verbannen van BotFragg. Neem contact op met de bot-eigenaar als je denkt dat dit een fout is.
