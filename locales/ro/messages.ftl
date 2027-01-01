error-command-quota = Ai folosit prea multe comenzi la rând. Încearcă din nou { $timestamp }.
error-command-failed = Nu am putut finaliza cererea. Încearcă din nou.
error-unexpected-failure = { error-command-failed }

    _Dezvoltatorul meu zice că la el merge. Norocosul._
error-bot-starting = Încă pornesc. Încearcă din nou în câteva clipe.
error-not-registered = Mai întâi, conectează-ți contul Riot cu `/conectare`.
error-account-unavailable = Acest cont nu mai este disponibil.
error-riot-auth-temporarily-unavailable = Autentificarea Riot nu este disponibilă momentan. Încearcă din nou mai târziu.
error-riot-login-expired = Sesiunea Riot a expirat. Autentifică-te din nou cu `/conectare`.
error-riot-services-unavailable = Serviciile Riot nu sunt disponibile momentan. Încearcă din nou mai târziu.

    _Riot își penalizează și propriile servere când sunt AFK?_

common-direct-message = Mesaj direct
common-next = Următorul
common-no = Nu
common-none-listed = Niciun element listat
common-not-specified = Nespecificat
common-page-of = Pagina { $page } din { $pages }
common-previous = Anterior
common-type = Tip
common-unavailable = Indisponibil
common-unknown = Necunoscut
common-xp = XP
common-yes = Da

account-already-selected = **{ $username }** este deja contul tău activ.
account-no-username = [Fără nume de utilizator]
account-not-found = Nu găsesc acest cont printre conturile tale conectate.
account-switched = Acum folosești contul **{ $number }. { $username }**.
accounts-entry = { $number }. { $username }
accounts-none-left = Nu ai niciun cont conectat.
accounts-page = Pagina { $page }/{ $pages }
accounts-page-invalid = Număr de pagină invalid.
accounts-title = Conturile tale conectate

component-button-other-owner = Acest buton aparține altui utilizator. Rulează tu comanda.
component-button-unavailable = Acest buton nu mai este disponibil.
component-select-other-owner = Acest meniu aparține altui utilizator.
component-select-unavailable = Acest meniu nu mai este disponibil.

command-account-name = cont
command-account-description = Schimbă contul tău VALORANT activ
command-accounts-name = conturi
command-accounts-description = Vezi conturile tale VALORANT conectate
command-alert-name = alertă
command-alert-description = Primește un mesaj direct când un skin apare în magazinul tău
command-alerts-name = alerte
command-alerts-description = Vezi și gestionează alertele pentru skinuri
command-balance-name = sold
command-balance-description = Vezi VP, Radianite și Credite Kingdom
command-battlepass-name = permis-de-luptă
command-battlepass-description = Vezi progresul permisului de luptă
command-botinfo-name = despre-bot
command-botinfo-description = Vezi informații despre BotFragg
command-bundles-name = pachete
command-bundles-description = Vezi pachetele aflate în prim-plan în magazin
command-deletedata-name = șterge-date
command-deletedata-description = Șterge definitiv datele tale BotFragg
command-donate-description = Susține dezvoltarea BotFragg
command-help-name = ajutor
command-help-description = Vezi comenzile BotFragg disponibile
command-links-name = linkuri
command-links-description = Vezi linkurile oficiale BotFragg
command-login-name = conectare
command-login-description = Conectează-ți contul Riot
command-logout-name = deconectare
command-logout-description = Deconectează-te, păstrând alertele și setările
command-missions-name = misiuni
command-missions-description = Vezi misiunile zilnice și săptămânale
command-nightmarket-name = piața-nocturnă
command-nightmarket-description = Vezi Piața nocturnă, când este disponibilă
command-penalties-name = sancțiuni
command-penalties-description = Vezi sancțiunile de matchmaking
command-ping-name = ping
command-ping-description = Vezi latența curentă a BotFragg
command-settings-name = setări
command-settings-description = Vezi sau modifică setările
command-settings-set-name = setează
command-settings-set-description = Modifică o setare
command-settings-view-name = vezi
command-settings-view-description = Vezi setările curente
command-shop-name = magazin
command-shop-description = Vezi magazinul tău zilnic
command-testalerts-name = testează-alertele
command-testalerts-description = Verifică dacă alertele pot fi trimise prin mesaje directe.

option-account-account-name = cont
option-alert-account-name = cont
option-alert-account-description = Alege un cont sau toate conturile. Lasă câmpul gol pentru a folosi setările tale.
option-account-account-description = Contul VALORANT conectat pe care vrei să îl selectezi
option-alert-skin-name = skin
option-alert-skin-description = Skinul pentru care vrei să primești o alertă
option-logout-account-name = cont
option-logout-account-description = Contul VALORANT conectat de la care vrei să te deconectezi
option-deletedata-confirm-name = confirmă
option-deletedata-confirm-description = Confirmă ștergerea definitivă a datelor tale
option-settings-set-setting-name = setare
option-settings-set-setting-description = Setarea pe care vrei să o modifici
option-shop-user-name = utilizator
option-shop-user-description = Utilizatorul al cărui magazin partajat vrei să îl vezi

ping-title = 🏓 Pong
ping-websocket-latency = Latența conexiunii WebSocket
ping-database-latency = Latența bazei de date

botinfo-title = Despre { $name }
botinfo-description = BotFragg este un asistent VALORANT care îți permite să vezi magazinul, soldul, progresul permisului de luptă și alertele.
botinfo-recent-commits = Commituri recente
botinfo-commits-unavailable = Istoricul commiturilor nu este disponibil momentan.
botinfo-no-commits = Nu s-au găsit commituri.
botinfo-commit = Commit
botinfo-commit-date = { $timestamp }
botinfo-community = Comunitate
botinfo-servers = **Servere:** { $count }
botinfo-registered-users = **Utilizatori înregistrați:** { $count }
botinfo-members = **Membri:** { $count }
botinfo-channels = **Canale:** { $count }
botinfo-commands = **Comenzi:** { $count }
botinfo-software = Software
botinfo-source-lines = **Linii de cod:** { $count }
botinfo-python = **Python:** { $version }
botinfo-discord-py = **discord.py:** { $version }
botinfo-process = Proces
botinfo-os = **Sistem de operare:** { $name }
botinfo-bot-uptime = **Timp de funcționare al botului:** { $timestamp }
botinfo-system-uptime = **Timp de funcționare al sistemului:** { $timestamp }
botinfo-process-cpu = **Utilizarea CPU a procesului:** { $value }{ $unit }
botinfo-memory = **Memorie:** { $value }{ $unit }

help-title = Ajutor BotFragg
help-intro = Toate comenzile sunt disponibile ca și comenzi slash (`/`).
help-command-entry = { $command } — { $description }
help-category-commands = Comenzile { $category }
help-category-misc = Diverse
help-category-valorant = VALORANT
links-title = 🔗 Linkuri
links-description = Folosește butoanele de mai jos pentru a accesa resursele BotFragg.
donate-title = 💜 Susține BotFragg
donate-description = BotFragg este gratuit și are codul sursă deschis. Dacă vrei să susții dezvoltarea, alege una dintre opțiunile de mai jos.

link-invite = Invită BotFragg
link-support = Server de asistență
link-vote = Votează pentru BotFragg
link-website = Site web
link-github = Depozitul GitHub

staff-owner-only = Această comandă este rezervată proprietarului botului.

dev-maintenance-title = Mentenanță în curs
dev-maintenance-description = BotFragg este în mentenanță. Încearcă din nou puțin mai târziu.
dev-maintenance-reason = Motiv
dev-announcement-title = Noutăți de la BotFragg
dev-announcement-read-button = Marchează ca citit
dev-announcement-read = Am marcat mesajul ca citit.

alert-already-exists = Ai deja o alertă pentru **{ $skin }**.
alert-created = Te anunț când apare **{ $skin }**.
alert-control-invalid = Acest control pentru alertă nu este valid.
alert-no-longer-exists = Această alertă nu mai există.
alert-page-invalid = Această pagină de alerte nu este validă.
alert-removed = Am șters alerta pentru **{ $skin }** din contul de mai jos.
alert-that-skin = acest skin
alert-unknown-skin = Skin necunoscut
alert-skin-not-found = Nu găsesc acest skin. Încearcă să-l alegi din sugestii.
alert-skin-no-longer-in-catalog = Acest skin nu mai este disponibil.
alert-test-message = Alertă de test · **{ $username }** · **{ $skin }**
    Oferta se schimbă { $timestamp }
alerts-empty = Nu ai alerte active.
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = Toate conturile
setting-alert-all-accounts = Creează implicit alerte noi pentru toate conturile conectate
settings-toggle-placeholder = Ce vrei să schimbi?
daily-shop-disable-button = Dezactivează mesajele zilnice despre magazin
daily-shop-disabled = Nu îți voi mai trimite oferta zilnică a magazinului. Alertele pentru skinuri rămân neschimbate.
alerts-title = Alertele tale
alerts-remove-button = Elimină alerta
alerts-credentials-expired = Sesiunea Riot a expirat pentru conturile de mai jos. Autentifică-te din nou în fiecare ca să pot verifica magazinul și să-ți trimit alerte.
test-alerts-dm-failed = Nu îți pot trimite un mesaj privat. Verifică setările de confidențialitate din Discord și încearcă din nou.
test-alerts-sent = Ți-am trimis un mesaj de test. Verifică mesajele private!
test-alerts-generic-message = Mesajul de test a ajuns! Se pare că țintesc mai bine în privat.

alert-notification = **{ $skin }** a apărut în magazinul zilnic al contului **{ $username }**! Oferta se schimbă { $timestamp }.

alert-notification-night-market = **{ $skin }** a apărut în Piața nocturnă a contului **{ $username }**! Oferta expiră { $timestamp }.

login-modal-title = Finalizează conectarea la Riot
login-modal-label = URL de conectare
login-modal-placeholder = Lipește URL-ul din browser
login-instructions-title = Conectare la Riot
login-instructions = Conectează-ți contul Riot pentru a vedea magazinul, soldul, progresul permisului de luptă și alertele.
login-instructions-step-1 = **1.** Selectează **Conectare la Riot** și autentifică-te pe site-ul Riot.
login-instructions-step-2 = **2.** După autentificare, poate apărea o pagină goală sau o eroare. Este normal. Lasă fila deschisă.
login-instructions-step-3 = **3.** Copiază adresa URL completă din bara de adrese a browserului.
login-instructions-step-4 = **4.** Selectează **Lipește URL-ul** și lipește URL-ul copiat pentru a finaliza conectarea.
login-security-notice = Lipește doar URL-ul. Nu partaja niciodată parola sau codurile de verificare.
login-source-notice = BotFragg este open source: [BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) - vezi [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md) pentru modul în care sunt tratate datele tale. Dacă BotFragg îți este util, ia în calcul să dai o stea repository-ului.
login-button = Conectare la Riot
login-paste-button = Lipește URL-ul
login-open-shop-button = Deschide magazinul meu
login-account-limit = Poți conecta maximum { $max_accounts } conturi.
login-account-already-linked = Acest cont Riot este deja conectat la un alt utilizator Discord.
login-code-missing = Nu am găsit codul de conectare. Copiază adresa URL completă din bara de adrese a browserului și încearcă din nou.
login-attempt-expired = Această încercare de conectare a expirat. Rulează `/conectare` pentru a încerca din nou.
login-code-rejected = Riot a respins codul de conectare. Este posibil să fi expirat sau să fi fost deja folosit.
login-nonce-mismatch = Răspunsul de conectare nu corespunde acestei încercări.
login-token-no-account = Riot nu a returnat un identificator de cont.
login-account-details-unavailable = Detaliile contului Riot nu sunt disponibile momentan.
login-account-details-missing = Detaliile contului Riot nu au putut fi încărcate.
login-failed = Autentificarea nu a reușit. Încearcă din nou cu `/conectare`.
login-success = Acum folosești contul **{ $username }**.

logout-account-not-found = Nu găsesc acest cont printre conturile tale conectate.
logout-success = Te-ai deconectat din contul **{ $username }**. Alertele și setările tale au fost păstrate.
deletedata-confirm-required = Setează opțiunea **confirmă** la **True** pentru a șterge definitiv datele.
deletedata-no-data = Nu există date BotFragg de șters. Jurnalele operaționale ale comenzilor sunt păstrate până la { $days } zile. Înregistrările de moderare, dacă există, sunt păstrate până când un operator le elimină.
deletedata-success = Datele contului tău au fost șterse definitiv. Jurnalele operaționale ale comenzilor sunt păstrate până la { $days } zile. Înregistrările de moderare, dacă există, sunt păstrate până când un operator le elimină.

battlepass-summary = **{ $act }** se încheie { $timestamp }
battlepass-current-act = Actul curent
battlepass-current-tier = Nivelul curent
battlepass-next-reward = Următoarea recompensă
battlepass-completed = Ai terminat permisul de luptă! Ai deblocat o pauză binemeritată.
battlepass-unknown-reward = Recompensă necunoscută
battlepass-radianite = Radianită
battlepass-reward-type-skin = Skin de armă
battlepass-reward-type-buddy = Talisman de armă
battlepass-reward-type-player-card = Carte de jucător
battlepass-reward-type-spray = Spray
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = Monedă
battlepass-reward-type-finished = Completat
battlepass-reward-type-unknown = Necunoscut
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = Misiunile tale
missions-empty = Nu ai misiuni active.
missions-group-expires = { $kind } · Expiră { $timestamp }
mission-group-daily = Misiuni zilnice
mission-group-weekly = Misiuni săptămânale
mission-group-other = Alte misiuni
missions-details-unavailable = Detaliile misiunii nu sunt disponibile
mission-default = Misiune
missions-xp = { $xp } XP
missions-xp-unavailable = XP indisponibil
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = Progres indisponibil

penalties-title = Sancțiuni de matchmaking
penalties-empty = Nu au fost găsite sancțiuni pentru **{ $player }**.
penalties-account = Cont: **{ $player }**
penalties-expires = **Expiră:** { $expiry }
penalties-games-remaining = **Jocuri rămase:** { $games }
penalties-platform-scope = **Se aplică pe:** { $scope }
penalties-all-platforms = Toate platformele
penalties-effects = **Efecte:** { $effects }
penalties-warning = **Avertisment:** { $warning }
penalties-warning-tier = Nivelul { $tier }
penalties-unknown-infraction = Abatere necunoscută
penalties-page-invalid = Această pagină de sancțiuni nu este validă.
penalties-effect-delayed-penalty = Penalizare amânată
penalties-effect-game-ban = Interdicție de joc
penalties-effect-queue-delay = Întârziere în coada de matchmaking
penalties-effect-queue-restriction = Restricție în coada de matchmaking
penalties-effect-ranked-rating-penalty = Penalizare la ratingul competitiv
penalties-effect-riot-restriction = Restricție Riot
penalties-effect-riot-notification = Notificare Riot
penalties-effect-xp-multiplier = Multiplicator XP
penalties-effect-premier-restriction = Restricție Premier
penalties-effect-warning = Avertisment

settings-view-title = Setările tale
settings-view-description = Alege o setare de mai jos ca să o activezi sau să o dezactivezi.
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    Alege Da pentru activare sau Nu pentru dezactivare.
settings-updated = Am salvat modificarea! **{ $setting }** → **{ $value }**
settings-unknown-setting = Setare necunoscută.
setting-daily-shop = Trimite-mi oferta zilnică în mesaj privat
setting-hide-ign = Ascunde-mi numele din joc
setting-night-market-alerts = Anunță-mă când un skin din lista mea apare în Piața nocturnă
setting-share-shop = Permite altora să-mi vadă magazinul cu /magazin

shop-user-not-sharing = Acest utilizator nu este înregistrat sau nu și-a partajat magazinul.
shop-daily-header = Magazinul zilnic al contului **{ $username }** (se reîmprospătează { $timestamp })
shop-night-market-header = Piața nocturnă pentru **{ $username }** (se încheie { $timestamp })
shop-night-market-summary = Economii totale: { $currency } **{ $total }** · Cea mai bună reducere: **{ $percent }%**
shop-accessory-header = Magazinul de accesorii pentru **{ $username }** (se reîmprospătează { $timestamp })
shop-night-market-button = Piața nocturnă
shop-featured-bundles-button = Pachete recomandate
shop-accessory-button = Magazinul de accesorii
shop-skin-button = Magazinul de skinuri
shop-account-select-placeholder = Schimbă contul
shop-skin-select-placeholder = Selectează un skin pentru a-i vedea videoclipurile
shop-available-until = Oferta expiră { $timestamp }
shop-price-unavailable = Preț indisponibil
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = Pachet recomandat
shop-control-invalid = Acest control nu este valid.
shop-bundle-selection-invalid = Acest pachet nu mai este disponibil. Rulează `/pachete` din nou.
shop-featured-bundle-unavailable = Acest pachet nu mai este disponibil.
shop-skin-selection-invalid = Acest skin nu mai este disponibil. Rulează `/magazin` din nou.
shop-skin-unavailable = Acest skin nu mai este disponibil. Rulează `/magazin` din nou.
shop-video-selection-invalid = Acest videoclip nu mai este disponibil. Rulează `/magazin` din nou.
skin-video-unavailable = Acest videoclip nu mai este disponibil.
skin-no-variants = Nu există videoclipuri de nivel sau de cromă pentru acest skin.
skin-variant-select-placeholder = Selectează un nivel sau o cromă
skin-variant-prompt = Selectează un videoclip de nivel sau de cromă pentru { $skin }.
shop-account-selection-invalid = Această selecție de cont nu este validă.
shop-night-market-none = **Momentan nu este disponibilă nicio Piață nocturnă.**
shop-accessory-all-owned = Momentan nu există accesorii disponibile.
skin-level = Nivel
skin-chroma = Cromă

bundles-currently-featured = Pachetele aflate acum în prim-plan în magazin.
bundles-title = Pachete recomandate
bundles-none-featured = Momentan nu există pachete în prim-plan.
bundles-select-placeholder = Selectează un pachet
bundles-price = Prețul pachetului: { $price }
bundles-omitted = { $count ->
    [one] 1 pachet suplimentar nu este afișat.
    [few] { $count } pachete suplimentare nu sunt afișate.
   *[other] { $count } de pachete suplimentare nu sunt afișate.
}
bundles-unmatched-items = { $count ->
    [one] 1 articol din pachet nu a putut fi identificat.
    [few] { $count } articole din pachet nu au putut fi identificate.
   *[other] { $count } de articole din pachet nu au putut fi identificate.
}
bundles-hidden-items = { $count ->
    [one] 1 articol suplimentar din pachet nu este afișat din cauza limitelor Discord.
    [few] { $count } articole suplimentare din pachet nu sunt afișate din cauza limitelor Discord.
   *[other] { $count } de articole suplimentare din pachet nu sunt afișate din cauza limitelor Discord.
}

balance-summary = Soldul tău
balance-vp = Puncte VALORANT
balance-rp = Puncte Radianite
balance-kc = Credite Kingdom

command-status-name = stare
command-status-description = Afișează starea serviciilor VALORANT pentru o regiune
option-status-region-name = regiune
option-status-region-description = Regiunea de verificat (implicit, cea a contului tău)
status-title = Starea VALORANT — { $region }
status-all-clear = Nu au fost raportate incidente sau lucrări de mentenanță active.
status-more = { $count ->
    [one] 1 intrare suplimentară nu este afișată.
    [few] { $count } intrări suplimentare nu sunt afișate.
   *[other] { $count } de intrări suplimentare nu sunt afișate.
}

command-crosshair-name = reticul
command-crosshair-description = Vezi și copiază reticulile din joc
command-crosshair-view-name = afiseaza
command-crosshair-view-description = Afișează profilul reticulului, codul de export și previzualizarea
crosshair-title = Reticul — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = Alege un profil de reticul
crosshair-current-profile = Profilul actual
crosshair-more-profiles = { $count ->
    [one] Încă un profil nu este afișat
    [few] Încă { $count } profiluri nu sunt afișate
    *[other] Încă { $count } de profiluri nu sunt afișate
}
crosshair-unavailable = Setările reticulului nu au putut fi încărcate. Încearcă din nou mai târziu.
crosshair-share-button = Distribuie
crosshair-refresh-button = Reîmprospătează
crosshair-share-preview-description = Exact aceasta va fi publicat pe acest canal.
crosshair-share-post = Publică
crosshair-share-cancel = Anulează
crosshair-share-success = Reticul distribuit.
crosshair-share-cancelled = Distribuire anulată.
crosshair-share-guild-only = Reticulele pot fi distribuite doar pe un canal de server.
crosshair-share-no-permission = BotFragg nu poate publica imagini pe acest canal.
crosshair-share-cooldown = { $seconds ->
    [one] Poți distribui din nou peste { $seconds } secundă.
    [few] Poți distribui din nou peste { $seconds } secunde.
    *[other] Poți distribui din nou peste { $seconds } de secunde.
}
crosshair-share-failed = Reticulul nu a putut fi distribuit.

command-profile-name = profil
command-profile-description = Afișează un profil VALORANT
profile-unranked = Neclasat
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = Maxim { $rank }
profile-level = Nivel { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = Meciuri competitive recente
profile-no-matches = Niciun meci recent
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = Competitiv

option-profile-user-name = utilizator
option-profile-user-description = Utilizatorul căruia vrei să-i vezi profilul
profile-user-not-sharing = Acest utilizator nu își partajează profilul.
profile-user-login-expired = Acest utilizator trebuie să se conecteze din nou la Riot.
profile-user-not-registered = Acest utilizator nu a conectat un cont Riot.
setting-share-profile = Permite altora să-mi vadă profilul cu /profil
profile-cooldown = { $seconds ->
    [one] Poți vedea alt profil peste { $seconds } secundă.
    [few] Poți vedea alt profil peste { $seconds } secunde.
    *[other] Poți vedea alt profil peste { $seconds } de secunde.
}

command-loadout-name = echipament
command-loadout-description = Afișează skinurile VALORANT echipate
loadout-group-sidearms = Pistoale
loadout-group-smgs-shotguns = Pistoale-mitralieră și puști
loadout-group-rifles = Puști
loadout-group-snipers-heavy = Lunetiști și arme grele
loadout-group-melee = Corp la corp
loadout-group-other = Altele
loadout-empty = Niciun skin tematic echipat
loadout-video-placeholder = Inspectează un skin echipat
loadout-video-selection-invalid = Acest videoclip nu mai este disponibil. Folosește `/echipament` pentru a alege altul.

# top.gg vote
command-vote-name = votează
command-vote-description = Votează pentru BotFragg pe top.gg
vote-description = Votează la fiecare 12 ore pentru a ajuta mai mulți jucători să găsească BotFragg.
vote-not-configured = Votarea nu este configurată pentru acest bot.
join-vote = Votează pentru BotFragg pe top.gg pentru a ajuta mai mulți jucători să îl găsească.
moderation-unbanned = Nu mai ești interzis să folosești BotFragg.
moderation-banned = Ești interzis să folosești BotFragg. Contactează proprietarul botului dacă crezi că este o greșeală.
