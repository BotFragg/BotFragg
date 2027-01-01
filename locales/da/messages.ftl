error-command-quota = Du har brugt for mange kommandoer i træk. Prøv igen { $timestamp }.
error-command-failed = Jeg kunne ikke gennemføre din anmodning. Prøv igen.
error-unexpected-failure = { error-command-failed }

    _Min udvikler siger, at det virker på hans computer. Heldige computer._
error-bot-starting = Jeg er stadig ved at starte. Prøv igen om lidt.
error-not-registered = Tilknyt først din Riot-konto med `/log-ind`.
error-account-unavailable = Denne konto er ikke længere tilgængelig.
error-riot-auth-temporarily-unavailable = Riot-godkendelse er midlertidigt utilgængelig. Prøv igen senere.
error-riot-login-expired = Din Riot-session er udløbet. Log ind igen med `/log-ind`.
error-riot-services-unavailable = Riots tjenester er utilgængelige lige nu. Prøv igen senere.

    _Giver Riot også sine egne servere straf for at være AFK?_

common-direct-message = Direkte besked
common-next = Næste
common-no = Nej
common-none-listed = Ingen elementer er angivet
common-not-specified = Ikke angivet
common-page-of = Side { $page } af { $pages }
common-previous = Forrige
common-type = Type
common-unavailable = Utilgængelig
common-unknown = Ukendt
common-xp = XP
common-yes = Ja

account-already-selected = **{ $username }** er allerede din aktive konto.
account-no-username = [Intet brugernavn]
account-not-found = Jeg kan ikke finde den konto blandt dine tilknyttede konti.
account-switched = Du bruger nu **{ $number }. { $username }**.
accounts-entry = { $number }. { $username }
accounts-none-left = Du har ingen tilknyttede konti.
accounts-page = Side { $page }/{ $pages }
accounts-page-invalid = Denne side er ugyldig.
accounts-title = Dine tilknyttede konti

component-button-other-owner = Denne knap tilhører en anden bruger. Kør selv kommandoen.
component-button-unavailable = Denne knap er ikke længere tilgængelig.
component-select-other-owner = Denne menu tilhører en anden bruger.
component-select-unavailable = Denne menu er ikke længere tilgængelig.

command-account-name = konto
command-account-description = Skift din aktive VALORANT-konto
command-accounts-name = tilknyttede-konti
command-accounts-description = Se dine tilknyttede VALORANT-konti
command-alert-name = notifikation
command-alert-description = Få en privat besked, når et skin vises i din butik
command-alerts-name = notifikationer
command-alerts-description = Se og administrer dine skin-notifikationer
command-balance-name = saldo
command-balance-description = Se din saldo af VP, Radianite og Kingdom Credits
command-battlepass-name = battlepass
command-battlepass-description = Se dine fremskridt i Battlepass
command-botinfo-name = om
command-botinfo-description = Se oplysninger om BotFragg
command-bundles-name = pakker
command-bundles-description = Se pakker, der vises i butikken lige nu
command-deletedata-name = slet-data
command-deletedata-description = Slet dine BotFragg-data permanent
command-donate-description = Støt udviklingen af BotFragg
command-help-name = hjælp
command-help-description = Se BotFraggs tilgængelige kommandoer
command-links-name = links
command-links-description = Se BotFraggs officielle links
command-login-name = log-ind
command-login-description = Tilknyt din Riot-konto
command-logout-name = log-ud
command-logout-description = Log ud af din konto uden at slette notifikationer og indstillinger
command-missions-name = missioner
command-missions-description = Se dine daglige og ugentlige missioner
command-nightmarket-name = natmarked
command-nightmarket-description = Se dit natmarked, når det er tilgængeligt
command-penalties-name = straffe
command-penalties-description = Se dine matchmaking-straffe
command-ping-name = ping
command-ping-description = Se BotFraggs aktuelle latenstid
command-settings-name = indstillinger
command-settings-description = Se eller rediger dine indstillinger
command-settings-set-name = indstil
command-settings-set-description = Rediger en indstilling
command-settings-view-name = vis
command-settings-view-description = Se dine aktuelle indstillinger
command-shop-name = butik
command-shop-description = Se dagens butik
command-testalerts-name = test-notifikation
command-testalerts-description = Kontrollér, om notifikationer kan sendes som private beskeder

option-account-account-name = konto
option-alert-account-name = konto
option-alert-account-description = Vælg én eller alle konti. Lad feltet stå tomt for at bruge dine indstillinger.
option-account-account-description = Tilknyttet VALORANT-konto, du vil skifte til
option-alert-skin-name = skin
option-alert-skin-description = Skin, du vil have en notifikation om
option-logout-account-name = konto
option-logout-account-description = Tilknyttet VALORANT-konto, du vil logge ud af
option-deletedata-confirm-name = bekræft
option-deletedata-confirm-description = Bekræft, at dine data skal slettes permanent
option-settings-set-setting-name = indstilling
option-settings-set-setting-description = Indstilling, du vil ændre
option-shop-user-name = bruger
option-shop-user-description = Bruger, hvis delte butik du vil se

ping-title = 🏓 Pong
ping-websocket-latency = WebSocket-latenstid
ping-database-latency = Databaselatenstid

botinfo-title = Om { $name }
botinfo-description = BotFragg er en VALORANT-bot, hvor du kan se din butik, saldo, Battlepass-fremskridt og notifikationer.
botinfo-recent-commits = Seneste commits
botinfo-commits-unavailable = Commit-historikken er ikke tilgængelig lige nu.
botinfo-no-commits = Ingen commits fundet.
botinfo-commit = Commit
botinfo-commit-date = { $timestamp }
botinfo-community = Fællesskab
botinfo-servers = **Servere:** { $count }
botinfo-registered-users = **Registrerede brugere:** { $count }
botinfo-members = **Medlemmer:** { $count }
botinfo-channels = **Kanaler:** { $count }
botinfo-commands = **Kommandoer:** { $count }
botinfo-software = Software
botinfo-source-lines = **Kodelinjer:** { $count }
botinfo-python = **Python:** { $version }
botinfo-discord-py = **discord.py:** { $version }
botinfo-process = Proces
botinfo-os = **Operativsystem:** { $name }
botinfo-bot-uptime = **Botoppetid:** { $timestamp }
botinfo-system-uptime = **Systemoppetid:** { $timestamp }
botinfo-process-cpu = **Processens CPU:** { $value }{ $unit }
botinfo-memory = **Hukommelse:** { $value }{ $unit }

help-title = BotFragg-hjælp
help-intro = Alle kommandoer kan bruges som slash-kommandoer (`/`).
help-command-entry = { $command } — { $description }
help-category-commands = Kommandoer: { $category }
help-category-misc = Diverse
help-category-valorant = VALORANT
links-title = 🔗 Links
links-description = Brug knapperne nedenfor til at åbne BotFraggs ressourcer.
donate-title = 💜 Støt BotFragg
donate-description = BotFragg er gratis og har åben kildekode. Vil du støtte udviklingen, kan du vælge en mulighed nedenfor.

link-invite = Invitér BotFragg
link-support = Supportserver
link-vote = Stem på BotFragg
link-website = Hjemmeside
link-github = GitHub-repository

staff-owner-only = Denne kommando er kun tilgængelig for botens ejer.

dev-maintenance-title = Vedligeholdelse i gang
dev-maintenance-description = BotFragg er ved at blive vedligeholdt. Prøv igen om lidt.
dev-maintenance-reason = Årsag
dev-announcement-title = Nyt fra BotFragg
dev-announcement-read-button = Markér som læst
dev-announcement-read = Jeg har markeret beskeden som læst.

alert-already-exists = Du har allerede slået beskeder til for **{ $skin }**.
alert-created = Jeg giver dig besked, når **{ $skin }** dukker op.
alert-control-invalid = Denne notifikationskontrol er ugyldig.
alert-no-longer-exists = Denne notifikation findes ikke længere.
alert-page-invalid = Denne notifikationsside er ugyldig.
alert-removed = Jeg har fjernet beskeden om **{ $skin }** for kontoen nedenfor.
alert-that-skin = dette skin
alert-unknown-skin = Ukendt skin
alert-skin-not-found = Jeg kan ikke finde det skin. Prøv at vælge et fra forslagene.
alert-skin-no-longer-in-catalog = Dette skin er ikke længere tilgængeligt.
alert-test-message = Testbesked · **{ $username }** · **{ $skin }**
    Udvalget skifter { $timestamp }
alerts-empty = Du har ingen aktive notifikationer.
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = Alle konti
setting-alert-all-accounts = Opret som standard nye skinnotifikationer for alle tilknyttede konti
settings-toggle-placeholder = Hvad vil du ændre?
daily-shop-disable-button = Slå daglige butiksbeskeder fra
daily-shop-disabled = Jeg sender dig ikke længere dagens butik i en privat besked. Dine skinnotifikationer er uændrede.
alerts-title = Dine notifikationer
alerts-remove-button = Fjern notifikation
alerts-credentials-expired = Din Riot-session er udløbet for kontiene nedenfor. Log ind på hver konto igen, så jeg kan tjekke butikken og sende dig beskeder.
test-alerts-dm-failed = Jeg kunne ikke sende dig en privat besked. Tjek dine privatlivsindstillinger på Discord, og prøv igen.
test-alerts-sent = Jeg har sendt dig en testbesked. Tjek dine private beskeder!
test-alerts-generic-message = Testbeskeden er fremme! Jeg sigter åbenbart bedre i DM’er.

alert-notification = **{ $skin }** er i dagens butik for **{ $username }**! Udvalget skifter { $timestamp }.

alert-notification-night-market = **{ $skin }** er på natmarkedet for **{ $username }**! Tilbuddet udløber { $timestamp }.

login-modal-title = Fuldfør Riot-login
login-modal-label = Login-URL
login-modal-placeholder = Indsæt URL'en fra din browser
login-instructions-title = Log ind på Riot
login-instructions = Tilknyt din Riot-konto for at se din butik, saldo, Battlepass-fremskridt og notifikationer.
login-instructions-step-1 = **1.** Vælg **Log ind på Riot**, og gennemfør login på Riots hjemmeside.
login-instructions-step-2 = **2.** Efter login kan der vises en tom side eller en fejl. Det er helt normalt. Lad fanen være åben.
login-instructions-step-3 = **3.** Kopiér hele URL'en fra browserens adresselinje.
login-instructions-step-4 = **4.** Vælg **Indsæt URL**, og indsæt den kopierede URL for at fuldføre tilknytningen.
login-security-notice = Indsæt kun URL'en. Del aldrig din adgangskode eller dine bekræftelseskoder.
login-source-notice = BotFragg er åben kildekode: [BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) - se [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md) for, hvordan dine data håndteres. Hvis BotFragg er nyttig for dig, så overvej at give repoet en stjerne.
login-button = Log ind på Riot
login-paste-button = Indsæt URL
login-open-shop-button = Åbn min butik
login-account-limit = Du kan højst have { $max_accounts } konti tilknyttet.
login-account-already-linked = Denne Riot-konto er allerede tilknyttet en anden Discord-bruger.
login-code-missing = Jeg kan ikke finde login-koden. Kopiér hele URL’en fra browserens adresselinje, og prøv igen.
login-attempt-expired = Dette loginforsøg er udløbet. Kør `/log-ind` for at prøve igen.
login-code-rejected = Riot afviste loginkoden. Den kan være udløbet eller allerede brugt.
login-nonce-mismatch = Login-svaret passer ikke til dette loginforsøg.
login-token-no-account = Riot returnerede ikke et konto-ID.
login-account-details-unavailable = Kontooplysninger fra Riot er ikke tilgængelige lige nu.
login-account-details-missing = Kontooplysningerne fra Riot kunne ikke indlæses.
login-failed = Jeg kunne ikke logge dig ind. Prøv igen med `/log-ind`.
login-success = Du er nu logget ind som **{ $username }**.

logout-account-not-found = Jeg kan ikke finde den konto blandt dine tilknyttede konti.
logout-success = Du er logget ud af **{ $username }**. Dine notifikationer og indstillinger er bevaret.
deletedata-confirm-required = Sæt **bekræft** til **Ja** for at slette dine data permanent.
deletedata-no-data = Der er ingen BotFragg-data at slette. Driftslogs for kommandoer opbevares i op til { $days } dage. Moderationsregistreringer, hvis der er nogen, opbevares, indtil en operatør fjerner dem.
deletedata-success = Dine kontodata er slettet permanent. Driftslogs for kommandoer opbevares i op til { $days } dage. Moderationsregistreringer, hvis der er nogen, opbevares, indtil en operatør fjerner dem.

battlepass-summary = **{ $act }** slutter { $timestamp }
battlepass-current-act = Aktuel Act
battlepass-current-tier = Aktuelt niveau
battlepass-next-reward = Næste belønning
battlepass-completed = Du har gennemført dit Battlepass! Nu har du låst op for en velfortjent pause.
battlepass-unknown-reward = Ukendt belønning
battlepass-radianite = Radianite
battlepass-reward-type-skin = Våbenskin
battlepass-reward-type-buddy = Gun buddy
battlepass-reward-type-player-card = Spillerkort
battlepass-reward-type-spray = Spray
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = Valuta
battlepass-reward-type-finished = Fuldført
battlepass-reward-type-unknown = Ukendt
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = Dine missioner
missions-empty = Du har ingen aktive missioner.
missions-group-expires = { $kind } · Udløber { $timestamp }
mission-group-daily = Daglige missioner
mission-group-weekly = Ugentlige missioner
mission-group-other = Missioner
missions-details-unavailable = Missionsdetaljer er ikke tilgængelige
mission-default = Mission
missions-xp = { $xp } XP
missions-xp-unavailable = XP er ikke tilgængelig
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = Fremskridt er ikke tilgængelige

penalties-title = Matchmaking-straffe
penalties-empty = Der blev ikke fundet nogen straffe for **{ $player }**.
penalties-account = Konto: **{ $player }**
penalties-expires = **Udløber:** { $expiry }
penalties-games-remaining = **Kampe tilbage:** { $games }
penalties-platform-scope = **Gælder for:** { $scope }
penalties-all-platforms = Alle platforme
penalties-effects = **Virkninger:** { $effects }
penalties-warning = **Advarsel:** { $warning }
penalties-warning-tier = Niveau { $tier }
penalties-unknown-infraction = Ukendt forseelse
penalties-page-invalid = Denne straffeside er ugyldig.
penalties-effect-delayed-penalty = Forsinket straf
penalties-effect-game-ban = Spilforbud
penalties-effect-queue-delay = Køforsinkelse
penalties-effect-queue-restriction = Købegrænsning
penalties-effect-ranked-rating-penalty = Straf for ranglistepoint
penalties-effect-riot-restriction = Riot-begrænsning
penalties-effect-riot-notification = Riot-meddelelse
penalties-effect-xp-multiplier = XP-multiplikator
penalties-effect-premier-restriction = Premier-begrænsning
penalties-effect-warning = Advarsel

settings-view-title = Dine indstillinger
settings-view-description = Vælg en indstilling nedenfor for at slå den til eller fra.
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    Vælg Ja for at slå til eller Nej for at slå fra.
settings-updated = Gemt! **{ $setting }** → **{ $value }**
settings-unknown-setting = Ukendt indstilling.
setting-daily-shop = Send mig dagens tilbud i en privat besked
setting-hide-ign = Skjul mit navn i spillet
setting-night-market-alerts = Giv mig besked, når et skin fra min liste dukker op på natmarkedet
setting-share-shop = Lad andre se min butik med /butik

shop-user-not-sharing = Denne bruger er ikke registreret eller har ikke delt sin butik.
shop-daily-header = Dagens butik for **{ $username }** (fornyes { $timestamp })
shop-night-market-header = Natmarkedet for **{ $username }** (slutter { $timestamp })
shop-night-market-summary = Samlet besparelse: { $currency } **{ $total }** · Bedste rabat: **{ $percent }%**
shop-accessory-header = Tilbehørsbutikken for **{ $username }** (fornyes { $timestamp })
shop-night-market-button = Natmarked
shop-featured-bundles-button = Fremhævede pakker
shop-accessory-button = Tilbehørsbutik
shop-skin-button = Skinbutik
shop-account-select-placeholder = Skift konto
shop-skin-select-placeholder = Vælg et skin for at se dets videoer
shop-available-until = Tilbuddet udløber { $timestamp }
shop-price-unavailable = Pris ikke tilgængelig
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = Fremhævet pakke
shop-control-invalid = Denne kontrol er ugyldig.
shop-bundle-selection-invalid = Denne pakke er ikke længere tilgængelig. Kør `/pakker` igen.
shop-featured-bundle-unavailable = Denne pakke er ikke længere tilgængelig.
shop-skin-selection-invalid = Dette skin er ikke længere tilgængeligt. Kør `/butik` igen.
shop-skin-unavailable = Dette skin er ikke længere tilgængeligt. Kør `/butik` igen.
shop-video-selection-invalid = Denne video er ikke længere tilgængelig. Kør `/butik` igen.
skin-video-unavailable = Denne video er ikke længere tilgængelig.
skin-no-variants = Der er ingen niveau- eller chromavideoer til dette skin.
skin-variant-select-placeholder = Vælg et niveau eller en chroma
skin-variant-prompt = Vælg videoen for et niveau eller en chroma til { $skin }.
shop-account-selection-invalid = Dette kontovalg er ugyldigt.
shop-night-market-none = **Natmarkedet er ikke tilgængeligt lige nu.**
shop-accessory-all-owned = Der er intet tilgængeligt tilbehør lige nu.
skin-level = Niveau
skin-chroma = Chroma

bundles-currently-featured = Pakker, der vises i butikken lige nu.
bundles-title = Fremhævede pakker
bundles-none-featured = Der er ingen fremhævede pakker lige nu.
bundles-select-placeholder = Vælg en pakke
bundles-price = Pakkepris: { $price }
bundles-omitted = { $count ->
    [one] 1 ekstra pakke vises ikke.
   *[other] { $count } ekstra pakker vises ikke.
}
bundles-unmatched-items = { $count ->
    [one] 1 pakkeelement kunne ikke identificeres.
   *[other] { $count } pakkeelementer kunne ikke identificeres.
}
bundles-hidden-items = { $count ->
    [one] 1 ekstra pakkeelement vises ikke på grund af Discords størrelsesgrænser.
   *[other] { $count } ekstra pakkeelementer vises ikke på grund af Discords størrelsesgrænser.
}

balance-summary = Din saldo
balance-vp = VALORANT Points
balance-rp = Radianite Points
balance-kc = Kingdom Credits

command-status-name = status
command-status-description = Viser status for VALORANT-tjenesterne i en region
option-status-region-name = region
option-status-region-description = Region, der skal kontrolleres (standard er kontoens region)
status-title = VALORANT-status — { $region }
status-all-clear = Der er ikke rapporteret aktive hændelser eller vedligeholdelse.
status-more = { $count ->
    [one] 1 yderligere post vises ikke.
   *[other] { $count } yderligere poster vises ikke.
}

command-crosshair-name = sigtekorn
command-crosshair-description = Se og kopier dine crosshairs fra spillet
command-crosshair-view-name = vis
command-crosshair-view-description = Vis crosshair-profil, eksportkode og forhåndsvisning
crosshair-title = Crosshair — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = Vælg en crosshair-profil
crosshair-current-profile = Nuværende profil
crosshair-more-profiles = { $count ->
    [one] 1 profil mere vises ikke
    *[other] { $count } flere profiler vises ikke
}
crosshair-unavailable = Dine crosshair-indstillinger kunne ikke indlæses. Prøv igen senere.
crosshair-share-button = Del
crosshair-refresh-button = Opdater
crosshair-share-preview-description = Det er præcis dette, der bliver slået op i denne kanal.
crosshair-share-post = Slå op
crosshair-share-cancel = Annuller
crosshair-share-success = Crosshairet er delt.
crosshair-share-cancelled = Deling annulleret.
crosshair-share-guild-only = Crosshairs kan kun deles i en serverkanal.
crosshair-share-no-permission = BotFragg kan ikke slå billeder op i denne kanal.
crosshair-share-cooldown = { $seconds ->
    [one] Vent { $seconds } sekund, før du deler igen.
    *[other] Vent { $seconds } sekunder, før du deler igen.
}
crosshair-share-failed = Crosshairet kunne ikke deles.

command-profile-name = profil
command-profile-description = Viser en VALORANT-profil
profile-unranked = Uplaceret
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = Højeste { $rank }
profile-level = Niveau { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = Seneste competitive-kampe
profile-no-matches = Ingen seneste kampe
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = Competitive

option-profile-user-name = bruger
option-profile-user-description = Bruger, hvis profil du vil se
profile-user-not-sharing = Denne bruger deler ikke sin profil.
profile-user-login-expired = Denne bruger skal logge ind på Riot igen.
profile-user-not-registered = Denne bruger har ikke tilknyttet en Riot-konto.
setting-share-profile = Lad andre se min profil med /profil
profile-cooldown = { $seconds ->
    [one] Vent { $seconds } sekund, før du ser en anden profil.
    *[other] Vent { $seconds } sekunder, før du ser en anden profil.
}

command-loadout-name = udstyr
command-loadout-description = Se dine udstyrede VALORANT-skins
loadout-group-sidearms = Pistoler
loadout-group-smgs-shotguns = Maskinpistoler og haglbøsser
loadout-group-rifles = Rifler
loadout-group-snipers-heavy = Snigskytter og tunge våben
loadout-group-melee = Nærkamp
loadout-group-other = Andet
loadout-empty = Ingen tema-skins udstyret
loadout-video-placeholder = Se et udstyret skin
loadout-video-selection-invalid = Videoen er ikke længere tilgængelig. Vælg en anden med `/udstyr`.

# top.gg vote
command-vote-name = stem
command-vote-description = Stem på BotFragg på top.gg
vote-description = Stem hver 12. time for at hjælpe flere spillere med at finde BotFragg.
vote-not-configured = Afstemning er ikke konfigureret for denne bot.
join-vote = Stem på BotFragg på top.gg for at hjælpe flere spillere med at finde den.
moderation-unbanned = Du er ikke længere udelukket fra at bruge BotFragg.
moderation-banned = Du er udelukket fra at bruge BotFragg. Kontakt bot ejeren, hvis du mener, det er en fejl.
