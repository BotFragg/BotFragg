error-command-quota = Du har använt för många kommandon i rad. Försök igen { $timestamp }.
error-command-failed = Jag kunde inte slutföra din begäran. Försök igen.
error-unexpected-failure = { error-command-failed }

    _Min utvecklare säger att det funkar på hans dator. Vilken tur för den._
error-bot-starting = Jag håller på att starta. Försök igen om en stund.
error-not-registered = Anslut först ditt Riot-konto med `/logga-in`.
error-account-unavailable = Det här kontot är inte längre tillgängligt.
error-riot-auth-temporarily-unavailable = Riots autentiseringstjänst är inte tillgänglig just nu. Försök igen senare.
error-riot-login-expired = Din Riot-session har gått ut. Logga in igen med `/logga-in`.
error-riot-services-unavailable = Riots tjänster är inte tillgängliga just nu. Försök igen senare.

    _Får Riots egna servrar också straff för att vara AFK?_

common-direct-message = Direktmeddelande
common-next = Nästa
common-no = Nej
common-none-listed = Inga listade
common-not-specified = Inte angivet
common-page-of = Sida { $page } av { $pages }
common-previous = Föregående
common-type = Typ
common-unavailable = Inte tillgängligt
common-unknown = Okänd
common-xp = XP
common-yes = Ja

account-already-selected = **{ $username }** är redan ditt aktiva konto.
account-no-username = [Inget användarnamn]
account-not-found = Jag hittar inte det kontot bland dina länkade konton.
account-switched = Du använder nu **{ $number }. { $username }**.
accounts-entry = { $number }. { $username }
accounts-none-left = Du har inga länkade konton.
accounts-page = Sida { $page }/{ $pages }
accounts-page-invalid = Ogiltig sida.
accounts-title = Dina länkade konton

component-button-other-owner = Den här knappen tillhör en annan användare. Kör kommandot själv.
component-button-unavailable = Den här knappen är inte längre tillgänglig.
component-select-other-owner = Den här menyn tillhör en annan användare.
component-select-unavailable = Den här menyn är inte längre tillgänglig.

command-account-name = konto
command-account-description = Byt ditt aktiva VALORANT-konto
command-accounts-name = konton
command-accounts-description = Visa dina länkade VALORANT-konton
command-alert-name = avisering
command-alert-description = Få ett direktmeddelande när ett skin dyker upp i din butik
command-alerts-name = aviseringar
command-alerts-description = Visa och hantera dina skinaviseringar
command-balance-name = saldo
command-balance-description = Visa dina VP, Radianite och Kingdom Credits
command-battlepass-name = stridspass
command-battlepass-description = Visa dina framsteg i stridspasset
command-botinfo-name = botinfo
command-botinfo-description = Visa information om BotFragg
command-bundles-name = paket
command-bundles-description = Visa paket som finns i butiken just nu
command-deletedata-name = radera-data
command-deletedata-description = Radera dina BotFragg-data permanent
command-donate-description = Stöd utvecklingen av BotFragg
command-help-name = hjälp
command-help-description = Visa tillgängliga BotFragg-kommandon
command-links-name = länkar
command-links-description = Visa officiella BotFragg-länkar
command-login-name = logga-in
command-login-description = Anslut ditt Riot-konto
command-logout-name = logga-ut
command-logout-description = Ta bort din inloggning men behåll aviseringar och inställningar
command-missions-name = uppdrag
command-missions-description = Visa dina dagliga och veckovisa uppdrag
command-nightmarket-name = nattmarknad
command-nightmarket-description = Visa din nattmarknad när den är tillgänglig
command-penalties-name = straff
command-penalties-description = Visa dina matchmaking-straff
command-ping-name = ping
command-ping-description = Visa BotFraggs aktuella svarstid
command-settings-name = inställningar
command-settings-description = Visa eller ändra dina inställningar
command-settings-set-name = ställ-in
command-settings-set-description = Ändra en inställning
command-settings-view-name = visa
command-settings-view-description = Visa dina aktuella inställningar
command-shop-name = butik
command-shop-description = Visa din dagliga butik
command-testalerts-name = testa-aviseringar
command-testalerts-description = Kontrollera om aviseringar kan skickas som direktmeddelanden

option-account-account-name = konto
option-alert-account-name = konto
option-alert-account-description = Välj ett eller alla konton. Lämna tomt för att använda dina inställningar.
option-account-account-description = Länkat VALORANT-konto att byta till
option-alert-skin-name = skin
option-alert-skin-description = Skin du vill få en avisering om
option-logout-account-name = konto
option-logout-account-description = Länkat konto att logga ut från
option-deletedata-confirm-name = bekräfta
option-deletedata-confirm-description = Bekräfta att dina data ska raderas permanent
option-settings-set-setting-name = inställning
option-settings-set-setting-description = Inställningen som ska ändras
option-shop-user-name = användare
option-shop-user-description = Användaren vars delade butik du vill visa

ping-title = 🏓 Pong
ping-websocket-latency = WebSocket-svarstid
ping-database-latency = Databasens svarstid

botinfo-title = Om { $name }
botinfo-description = BotFragg är en VALORANT-kompanjon som hjälper dig att se din butik, ditt saldo, dina framsteg i stridspasset och dina aviseringar.
botinfo-recent-commits = Senaste commits
botinfo-commits-unavailable = Commit-historiken är inte tillgänglig just nu.
botinfo-no-commits = Inga commits hittades.
botinfo-commit = Commit
botinfo-commit-date = { $timestamp }
botinfo-community = Gemenskap
botinfo-servers = **Servrar:** { $count }
botinfo-registered-users = **Registrerade användare:** { $count }
botinfo-members = **Medlemmar:** { $count }
botinfo-channels = **Kanaler:** { $count }
botinfo-commands = **Kommandon:** { $count }
botinfo-software = Programvara
botinfo-source-lines = **Källkodsrader:** { $count }
botinfo-python = **Python:** { $version }
botinfo-discord-py = **discord.py:** { $version }
botinfo-process = Process
botinfo-os = **Operativsystem:** { $name }
botinfo-bot-uptime = **Botens drifttid:** { $timestamp }
botinfo-system-uptime = **Systemets drifttid:** { $timestamp }
botinfo-process-cpu = **Processorns CPU-användning:** { $value }{ $unit }
botinfo-memory = **Minne:** { $value }{ $unit }

help-title = BotFragg-hjälp
help-intro = Alla kommandon är tillgängliga som snedstreckskommandon (`/`).
help-command-entry = { $command } — { $description }
help-category-commands = Kommandon ({ $category })
help-category-misc = Övrigt
help-category-valorant = VALORANT
links-title = 🔗 Länkar
links-description = Använd knapparna nedan för att öppna BotFraggs resurser.
donate-title = 💜 Stöd BotFragg
donate-description = BotFragg är gratis och har öppen källkod. Om du vill stödja utvecklingen kan du välja ett alternativ nedan.

link-invite = Bjud in BotFragg
link-support = Supportserver
link-vote = Rösta på BotFragg
link-website = Webbplats
link-github = GitHub-repo

staff-owner-only = Det här kommandot är endast tillgängligt för botägaren.

dev-maintenance-title = Underhåll pågår
dev-maintenance-description = Underhåll pågår just nu. Försök igen om en stund.
dev-maintenance-reason = Anledning
dev-announcement-title = Nytt från BotFragg
dev-announcement-read-button = Markera som läst
dev-announcement-read = Jag har markerat meddelandet som läst.

alert-already-exists = Du har redan en avisering för **{ $skin }**.
alert-created = Jag säger till när **{ $skin }** dyker upp.
alert-control-invalid = Den här aviseringskontrollen är ogiltig.
alert-no-longer-exists = Den här aviseringen finns inte längre.
alert-page-invalid = Den här aviseringssidan är ogiltig.
alert-removed = Jag har tagit bort aviseringen om **{ $skin }** för kontot nedan.
alert-that-skin = det här skinnet
alert-unknown-skin = Okänt skin
alert-skin-not-found = Jag hittar inte det skinnet. Prova att välja ett av förslagen.
alert-skin-no-longer-in-catalog = Det här skinnet är inte längre tillgängligt.
alert-test-message = Testavisering · **{ $username }** · **{ $skin }**
    Utbudet byts ut { $timestamp }
alerts-empty = Du har inga aktiva aviseringar.
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = Alla konton
setting-alert-all-accounts = Skapa nya aviseringar för alla länkade konton som standard
settings-toggle-placeholder = Vad vill du ändra?
daily-shop-disable-button = Stäng av dagliga butiksmeddelanden
daily-shop-disabled = Jag skickar inte längre dagens butik via DM. Dina skinaviseringar är oförändrade.
alerts-title = Dina aviseringar
alerts-remove-button = Ta bort avisering
alerts-credentials-expired = Riot-sessionen har gått ut för kontona nedan. Logga in på varje konto igen så kan jag kolla butiken och skicka aviseringar till dig.
test-alerts-dm-failed = Jag kunde inte skicka ett DM till dig. Kolla dina sekretessinställningar i Discord och försök igen.
test-alerts-sent = Jag har skickat ett testmeddelande. Kolla dina DM!
test-alerts-generic-message = Testmeddelandet kom fram! Jag siktar visst bättre i DM.

alert-notification = **{ $skin }** finns i dagens butik för **{ $username }**! Utbudet byts ut { $timestamp }.

alert-notification-night-market = **{ $skin }** finns på nattmarknaden för **{ $username }**! Erbjudandet går ut { $timestamp }.

login-modal-title = Slutför Riot-inloggningen
login-modal-label = Inloggnings-URL
login-modal-placeholder = Klistra in webbadressen från webbläsaren
login-instructions-title = Logga in på Riot
login-instructions = Anslut ditt Riot-konto för att se din butik, ditt saldo, dina framsteg i stridspasset och dina aviseringar.
login-instructions-step-1 = **1.** Välj **Logga in på Riot** och logga in på Riots webbplats.
login-instructions-step-2 = **2.** Efter inloggningen kan en tom sida eller ett felmeddelande visas. Det är förväntat. Låt fliken vara öppen.
login-instructions-step-3 = **3.** Kopiera hela webbadressen från webbläsarens adressfält.
login-instructions-step-4 = **4.** Välj **Klistra in URL** och klistra in den kopierade adressen för att slutföra anslutningen.
login-security-notice = Klistra bara in webbadressen. Dela aldrig ditt lösenord eller dina verifieringskoder.
login-source-notice = BotFragg är öppen källkod: [BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) - se [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md) för hur dina uppgifter hanteras. Om BotFragg är användbart för dig kan du ge repot en stjärna.
login-button = Logga in på Riot
login-paste-button = Klistra in URL
login-open-shop-button = Öppna min butik
login-account-limit = Du kan ha högst { $max_accounts } konton.
login-account-already-linked = Det här Riot-kontot är redan länkat till en annan Discord-användare.
login-code-missing = Jag hittar ingen inloggningskod. Kopiera hela webbadressen från webbläsarens adressfält och försök igen.
login-attempt-expired = Inloggningsförsöket har gått ut. Kör `/logga-in` för att försöka igen.
login-code-rejected = Riot avvisade inloggningskoden. Den kan ha gått ut eller redan ha använts.
login-nonce-mismatch = Inloggningssvaret matchar inte det här inloggningsförsöket.
login-token-no-account = Riot returnerade ingen kontoidentifierare.
login-account-details-unavailable = Riot-kontouppgifterna är inte tillgängliga just nu.
login-account-details-missing = Det gick inte att hämta Riot-kontouppgifterna.
login-failed = Det gick inte att logga in. Försök igen med `/logga-in`.
login-success = Du är nu inloggad som **{ $username }**.

logout-account-not-found = Jag hittar inte det kontot bland dina länkade konton.
logout-success = Du har loggat ut från **{ $username }**. Dina aviseringar och inställningar har behållits.
deletedata-confirm-required = Välj **True** för alternativet **bekräfta** om du vill radera dina data permanent.
deletedata-no-data = Det finns inga BotFragg-data att radera. Driftsloggar för kommandon sparas i upp till { $days } dagar. Modereringsposter, om sådana finns, sparas tills en operatör tar bort dem.
deletedata-success = Dina kontouppgifter har raderats permanent. Driftsloggar för kommandon sparas i upp till { $days } dagar. Modereringsposter, om sådana finns, sparas tills en operatör tar bort dem.

battlepass-summary = **{ $act }** avslutas { $timestamp }
battlepass-current-act = Aktuell akt
battlepass-current-tier = Aktuell nivå
battlepass-next-reward = Nästa belöning
battlepass-completed = Stridspasset är klart! Du har låst upp en välförtjänt paus.
battlepass-unknown-reward = Okänd belöning
battlepass-radianite = Radianite
battlepass-reward-type-skin = Vapenskin
battlepass-reward-type-buddy = Vapenkompis
battlepass-reward-type-player-card = Spelarkort
battlepass-reward-type-spray = Spray
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = Valuta
battlepass-reward-type-finished = Slutfört
battlepass-reward-type-unknown = Okänd
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = Dina uppdrag
missions-empty = Du har inga aktiva uppdrag.
missions-group-expires = { $kind } · Går ut { $timestamp }
mission-group-daily = Dagliga uppdrag
mission-group-weekly = Veckovisa uppdrag
mission-group-other = Uppdrag
missions-details-unavailable = Uppdragsdetaljer är inte tillgängliga
mission-default = Uppdrag
missions-xp = { $xp } XP
missions-xp-unavailable = XP är inte tillgängligt
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = Framsteg är inte tillgängliga

penalties-title = Matchmaking-straff
penalties-empty = Inga straff hittades för **{ $player }**.
penalties-account = Konto: **{ $player }**
penalties-expires = **Går ut:** { $expiry }
penalties-games-remaining = **Matcher kvar:** { $games }
penalties-platform-scope = **Gäller:** { $scope }
penalties-all-platforms = Alla plattformar
penalties-effects = **Effekter:** { $effects }
penalties-warning = **Varning:** { $warning }
penalties-warning-tier = Nivå { $tier }
penalties-unknown-infraction = Okänd överträdelse
penalties-page-invalid = Den här straffsidan är ogiltig.
penalties-effect-delayed-penalty = Fördröjt straff
penalties-effect-game-ban = Spelavstängning
penalties-effect-queue-delay = Köfördröjning
penalties-effect-queue-restriction = Köbegränsning
penalties-effect-ranked-rating-penalty = Ranked-betygsstraff
penalties-effect-riot-restriction = Riot-begränsning
penalties-effect-riot-notification = Riot-meddelande
penalties-effect-xp-multiplier = XP-multiplikator
penalties-effect-premier-restriction = Premier-begränsning
penalties-effect-warning = Varning

settings-view-title = Dina inställningar
settings-view-description = Välj en inställning nedan för att slå på eller av den.
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    Välj Ja för att slå på eller Nej för att slå av.
settings-updated = Sparat! **{ $setting }** → **{ $value }**
settings-unknown-setting = Okänd inställning.
setting-daily-shop = Skicka dagens erbjudanden till mig via DM
setting-hide-ign = Dölj mitt namn i spelet
setting-night-market-alerts = Säg till när ett skin från min lista dyker upp på nattmarknaden
setting-share-shop = Låt andra se min butik med /butik

shop-user-not-sharing = Användaren är inte registrerad eller har inte delat sin butik.
shop-daily-header = Daglig butik för **{ $username }** (uppdateras { $timestamp })
shop-night-market-header = Nattmarknaden för **{ $username }** (går ut { $timestamp })
shop-night-market-summary = Total besparing: { $currency } **{ $total }** · Bästa rabatt: **{ $percent }%**
shop-accessory-header = Tillbehörsbutiken för **{ $username }** (uppdateras { $timestamp })
shop-night-market-button = Nattmarknad
shop-featured-bundles-button = Utvalda paket
shop-accessory-button = Tillbehörsbutik
shop-skin-button = Skinbutik
shop-account-select-placeholder = Byt konto
shop-skin-select-placeholder = Välj ett skin för att visa dess videor
shop-available-until = Erbjudandet går ut { $timestamp }
shop-price-unavailable = Priset är inte tillgängligt
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = Utvalt paket
shop-control-invalid = Den här kontrollen är ogiltig.
shop-bundle-selection-invalid = Det här paketet är inte längre tillgängligt. Kör `/paket` igen.
shop-featured-bundle-unavailable = Det här utvalda paketet är inte längre tillgängligt.
shop-skin-selection-invalid = Det här skinnet är inte längre tillgängligt. Kör `/butik` igen.
shop-skin-unavailable = Det här skinnet är inte längre tillgängligt. Kör `/butik` igen.
shop-video-selection-invalid = Den här videon är inte längre tillgänglig. Kör `/butik` igen.
skin-video-unavailable = Den här videon är inte längre tillgänglig.
skin-no-variants = Det finns inga nivå- eller chromavideor för det här skinnet.
skin-variant-select-placeholder = Välj en nivå eller chroma
skin-variant-prompt = Välj en video för en nivå eller chroma till { $skin }.
shop-account-selection-invalid = Det här kontovalet är ogiltigt.
shop-night-market-none = **Ingen nattmarknad är tillgänglig just nu.**
shop-accessory-all-owned = Det finns inga tillgängliga tillbehör just nu.
skin-level = Nivå
skin-chroma = Chroma

bundles-currently-featured = Paket som visas i butiken just nu.
bundles-title = Utvalda paket
bundles-none-featured = Inga paket visas i butiken just nu.
bundles-select-placeholder = Välj ett paket
bundles-price = Paketpris: { $price }
bundles-omitted = { $count ->
    [one] Ytterligare ett paket visas inte.
   *[other] { $count } ytterligare paket visas inte.
}
bundles-unmatched-items = { $count ->
    [one] Ett paketföremål kunde inte identifieras.
   *[other] { $count } paketföremål kunde inte identifieras.
}
bundles-hidden-items = { $count ->
    [one] Ett extra paketföremål visas inte på grund av Discords storleksbegränsningar.
   *[other] { $count } extra paketföremål visas inte på grund av Discords storleksbegränsningar.
}

balance-summary = Ditt saldo
balance-vp = VALORANT-poäng
balance-rp = Radianite-poäng
balance-kc = Kingdom Credits

command-status-name = status
command-status-description = Visar status för VALORANT-tjänsterna i en region
option-status-region-name = region
option-status-region-description = Region att kontrollera (standard är ditt kontos region)
status-title = VALORANT-status — { $region }
status-all-clear = Inga aktiva incidenter eller underhåll har rapporterats.
status-more = { $count ->
    [one] 1 ytterligare post visas inte.
   *[other] { $count } ytterligare poster visas inte.
}

command-crosshair-name = riktmedel
command-crosshair-description = Visa och kopiera dina crosshairs från spelet
command-crosshair-view-name = visa
command-crosshair-view-description = Visar crosshair-profil, exportkod och förhandsvisning
crosshair-title = Crosshair — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = Välj en crosshair-profil
crosshair-current-profile = Nuvarande profil
crosshair-more-profiles = { $count ->
    [one] Ytterligare 1 profil visas inte
    *[other] Ytterligare { $count } profiler visas inte
}
crosshair-unavailable = Dina crosshair-inställningar kunde inte laddas. Försök igen senare.
crosshair-share-button = Dela
crosshair-refresh-button = Uppdatera
crosshair-share-preview-description = Det är exakt detta som publiceras i den här kanalen.
crosshair-share-post = Publicera
crosshair-share-cancel = Avbryt
crosshair-share-success = Crosshair delad.
crosshair-share-cancelled = Delning avbruten.
crosshair-share-guild-only = Crosshairs kan bara delas i en serverkanal.
crosshair-share-no-permission = BotFragg kan inte publicera bilder i den här kanalen.
crosshair-share-cooldown = { $seconds ->
    [one] Vänta { $seconds } sekund innan du delar igen.
    *[other] Vänta { $seconds } sekunder innan du delar igen.
}
crosshair-share-failed = Crosshairet kunde inte delas.

command-profile-name = profil
command-profile-description = Visar en VALORANT-profil
profile-unranked = Orankad
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = Topp { $rank }
profile-level = Nivå { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = Senaste competitive-matcher
profile-no-matches = Inga senaste matcher
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = Competitive

option-profile-user-name = användare
option-profile-user-description = Användaren du vill se profilen för
profile-user-not-sharing = Den användaren delar inte sin profil.
profile-user-login-expired = Den användaren måste logga in på Riot igen.
profile-user-not-registered = Den användaren har inte kopplat ett Riot-konto.
setting-share-profile = Låt andra se min profil med /profil
profile-cooldown = { $seconds ->
    [one] Vänta { $seconds } sekund innan du tittar på en annan profil.
    *[other] Vänta { $seconds } sekunder innan du tittar på en annan profil.
}

command-loadout-name = utrustning
command-loadout-description = Visar dina utrustade VALORANT-skins
loadout-group-sidearms = Pistoler
loadout-group-smgs-shotguns = K-pistar och hagelgevär
loadout-group-rifles = Gevär
loadout-group-snipers-heavy = Prickskyttegevär och tunga vapen
loadout-group-melee = Närstrid
loadout-group-other = Övrigt
loadout-empty = Inga temaskins är utrustade
loadout-video-placeholder = Granska en utrustad skin
loadout-video-selection-invalid = Den här videon är inte längre tillgänglig. Välj en annan med `/utrustning`.

# top.gg vote
command-vote-name = rösta
command-vote-description = Rösta på BotFragg på top.gg
vote-description = Rösta var 12:e timme för att hjälpa fler spelare att hitta BotFragg.
vote-not-configured = Röstning är inte konfigurerad för den här boten.
join-vote = Rösta på BotFragg på top.gg för att hjälpa fler spelare att hitta den.
moderation-unbanned = Du är inte längre avstängd från att använda BotFragg.
moderation-banned = Du är avstängd från att använda BotFragg. Kontakta botägaren om du tror att detta är ett misstag.
