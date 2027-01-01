error-command-quota = Túl sok parancsot adtál ki egymás után. Próbáld újra { $timestamp }.
error-command-failed = Nem tudtam teljesíteni a kérésedet. Próbáld újra.
error-unexpected-failure = { error-command-failed }

    _A fejlesztőm szerint nála működik. Jó neki._
error-bot-starting = Még indulok. Próbáld újra egy kicsit később.
error-not-registered = Először kapcsold össze a Riot-fiókodat a `/bejelentkezes` paranccsal.
error-account-unavailable = Ez a fiók már nem érhető el.
error-riot-auth-temporarily-unavailable = A Riot-hitelesítés átmenetileg nem érhető el. Próbáld újra később.
error-riot-login-expired = Lejárt a Riot-munkameneted. Jelentkezz be újra a `/bejelentkezes` paranccsal.
error-riot-services-unavailable = A Riot szolgáltatásai jelenleg nem érhetők el. Próbáld újra később.

    _A Riot a saját szervereinek is oszt AFK-büntetést?_

common-direct-message = Privát üzenet
common-next = Következő
common-no = Nem
common-none-listed = Nincs felsorolva elem
common-not-specified = Nincs megadva
common-page-of = { $page }. oldal / { $pages }
common-previous = Előző
common-type = Típus
common-unavailable = Nem érhető el
common-unknown = Ismeretlen
common-xp = XP
common-yes = Igen

account-already-selected = **{ $username }** már az aktív fiókod.
account-no-username = [Nincs felhasználónév]
account-not-found = Nem találom ezt a fiókot a kapcsolt fiókjaid között.
account-switched = Mostantól **{ $number }. { $username }** az aktív fiókod.
accounts-entry = { $number }. { $username }
accounts-none-left = Nincs kapcsolt fiókod.
accounts-page = { $page}/{ $pages }. oldal
accounts-page-invalid = Érvénytelen oldal.
accounts-title = Kapcsolt fiókjaid

component-button-other-owner = Ez a gomb egy másik felhasználóhoz tartozik. Indítsd el te a parancsot.
component-button-unavailable = Ez a gomb már nem érhető el.
component-select-other-owner = Ez a menü egy másik felhasználóhoz tartozik.
component-select-unavailable = Ez a menü már nem érhető el.

command-account-name = fiok
command-account-description = Aktív VALORANT-fiók váltása
command-accounts-name = fiokok
command-accounts-description = Kapcsolt VALORANT-fiókok megtekintése
command-alert-name = ertesites
command-alert-description = Privát üzenet kérése, ha egy skin megjelenik a boltodban
command-alerts-name = ertesitesek
command-alerts-description = Skinértesítések megtekintése és kezelése
command-balance-name = egyenleg
command-balance-description = VP-, Radianite- és Kingdom Credits-egyenleg megtekintése
command-battlepass-name = harci-berlet
command-battlepass-description = Battle Pass-haladás megtekintése
command-botinfo-name = info
command-botinfo-description = Információk megtekintése a BotFragg botról
command-bundles-name = csomagok
command-bundles-description = Az üzletben jelenleg kiemelt csomagok megtekintése
command-deletedata-name = adatok-torlese
command-deletedata-description = BotFragg-adataid végleges törlése
command-donate-description = Támogasd a BotFragg fejlesztését
command-help-name = sugo
command-help-description = A BotFragg elérhető parancsainak megtekintése
command-links-name = linkek
command-links-description = A BotFragg hivatalos linkjeinek megtekintése
command-login-name = bejelentkezes
command-login-description = Riot-fiók összekapcsolása
command-logout-name = kijelentkezes
command-logout-description = Kijelentkezés az értesítések és beállítások megtartásával
command-missions-name = kuldetesek
command-missions-description = Napi és heti küldetések megtekintése
command-nightmarket-name = ejszakai-piac
command-nightmarket-description = Az Éjszakai Piac megtekintése, ha elérhető
command-penalties-name = buntetesek
command-penalties-description = Meccskeresési büntetéseid megtekintése
command-ping-name = ping
command-ping-description = A BotFragg aktuális késleltetésének megtekintése
command-settings-name = beallitasok
command-settings-description = Beállítások megtekintése vagy módosítása
command-settings-set-name = modosit
command-settings-set-description = Beállítás módosítása
command-settings-view-name = megtekintes
command-settings-view-description = Aktuális beállításaid megtekintése
command-shop-name = bolt
command-shop-description = Napi bolt megtekintése
command-testalerts-name = ertesites-teszt
command-testalerts-description = Ellenőrizd, hogy elküldhetők-e az értesítések privát üzenetben

option-account-account-name = fiok
option-alert-account-name = fiok
option-alert-account-description = Válassz egy fiókot vagy az összeset. Hagyd üresen a beállításaid használatához.
option-account-account-description = A kapcsolt VALORANT-fiók, amelyre váltani szeretnél
option-alert-skin-name = skin
option-alert-skin-description = Skin, amelyről értesítést szeretnél kapni
option-logout-account-name = fiok
option-logout-account-description = A kapcsolt VALORANT-fiók, amelyből ki szeretnél jelentkezni
option-deletedata-confirm-name = megerosites
option-deletedata-confirm-description = Erősítsd meg az adataid végleges törlését
option-settings-set-setting-name = beallitas
option-settings-set-setting-description = Módosítandó beállítás
option-shop-user-name = felhasznalo
option-shop-user-description = A felhasználó, akinek a megosztott boltját meg szeretnéd nézni

ping-title = 🏓 Pong
ping-websocket-latency = WebSocket-késleltetés
ping-database-latency = Adatbázis-késleltetés

botinfo-title = { $name } névjegye
botinfo-description = A BotFragg egy VALORANT-segéd, amellyel megtekintheted a boltodat, az egyenlegedet, a Battle Pass-haladásodat és az értesítéseidet.
botinfo-recent-commits = Legutóbbi commitok
botinfo-commits-unavailable = A commitelőzmények jelenleg nem érhetők el.
botinfo-no-commits = Nem található commit.
botinfo-commit = Commit
botinfo-commit-date = { $timestamp }
botinfo-community = Közösség
botinfo-servers = **Szerverek:** { $count }
botinfo-registered-users = **Regisztrált felhasználók:** { $count }
botinfo-members = **Tagok:** { $count }
botinfo-channels = **Csatornák:** { $count }
botinfo-commands = **Parancsok:** { $count }
botinfo-software = Szoftver
botinfo-source-lines = **Forráskódsorok:** { $count }
botinfo-python = **Python:** { $version }
botinfo-discord-py = **discord.py:** { $version }
botinfo-process = Folyamat
botinfo-os = **Operációs rendszer:** { $name }
botinfo-bot-uptime = **Bot működési ideje:** { $timestamp }
botinfo-system-uptime = **Rendszer működési ideje:** { $timestamp }
botinfo-process-cpu = **Folyamat CPU-használata:** { $value }{ $unit }
botinfo-memory = **Memória:** { $value }{ $unit }

help-title = BotFragg súgó
help-intro = Minden parancs slash parancsként (`/`) érhető el.
help-command-entry = { $command } — { $description }
help-category-commands = { $category } parancsok
help-category-misc = Egyéb
help-category-valorant = VALORANT
links-title = 🔗 Linkek
links-description = Az alábbi gombokkal érheted el a BotFragg forrásait.
donate-title = 💜 A BotFragg támogatása
donate-description = A BotFragg ingyenes és nyílt forráskódú. Ha szeretnéd támogatni a fejlesztést, válassz az alábbi lehetőségek közül.

link-invite = BotFragg meghívása
link-support = Támogatói szerver
link-vote = Szavazz a BotFraggra
link-website = Weboldal
link-github = GitHub-adattár

staff-owner-only = Ez a parancs csak a bot tulajdonosának érhető el.

dev-maintenance-title = Karbantartás
dev-maintenance-description = Épp karbantartás zajlik. Próbáld újra később.
dev-maintenance-reason = Ok
dev-announcement-title = BotFragg-hírek
dev-announcement-read-button = Megjelölés olvasottként
dev-announcement-read = Olvasottnak jelöltem az üzenetet.

alert-already-exists = **{ $skin }** már szerepel a figyelőlistádon.
alert-created = Szólok, amint **{ $skin }** megjelenik.
alert-control-invalid = Ez az értesítésvezérlő érvénytelen.
alert-no-longer-exists = Ez az értesítés már nem létezik.
alert-page-invalid = Ez az értesítési oldal érvénytelen.
alert-removed = Az alábbi fióknál kikapcsoltam az értesítést erről a skinről (**{ $skin }**).
alert-that-skin = ez a skin
alert-unknown-skin = Ismeretlen skin
alert-skin-not-found = Nem találom ezt a skint. Próbáld meg kiválasztani a javaslatok közül.
alert-skin-no-longer-in-catalog = Ez a skin már nem érhető el.
alert-test-message = Tesztértesítés · **{ $username }** · **{ $skin }**
    A bolt { $timestamp } frissül
alerts-empty = Nincsenek aktív értesítéseid.
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = Összes fiók
setting-alert-all-accounts = Alapból minden összekapcsolt fiókomra kérek új skinértesítéseket
settings-toggle-placeholder = Min szeretnél változtatni?
daily-shop-disable-button = Napi bolti üzenetek kikapcsolása
daily-shop-disabled = Többé nem küldöm el a napi bolti ajánlatot. A skinértesítéseid nem változtak.
alerts-title = Értesítéseid
alerts-remove-button = Értesítés eltávolítása
alerts-credentials-expired = Az alábbi fiókok Riot-munkamenete lejárt. Jelentkezz be újra mindegyikbe, hogy ellenőrizhessem a boltot és értesíthesselek.
test-alerts-dm-failed = Nem tudtam privát üzenetet küldeni. Ellenőrizd a Discord adatvédelmi beállításait, és próbáld újra.
test-alerts-sent = Küldtem egy tesztüzenetet. Nézd meg a privát üzeneteidet!
test-alerts-generic-message = Megérkezett a tesztértesítés! Privátban valahogy jobban célzok.

alert-notification = **{ $skin }** megjelent **{ $username }** napi boltjában! A kínálat { $timestamp } frissül.

alert-notification-night-market = **{ $skin }** megjelent **{ $username }** Éjszakai Piacán! Az ajánlat { $timestamp } lejár.

login-modal-title = Riot-bejelentkezés befejezése
login-modal-label = Bejelentkezési URL
login-modal-placeholder = Illeszd be a böngészőben megjelenő URL-t
login-instructions-title = Bejelentkezés a Riotba
login-instructions = Kapcsold össze a Riot-fiókodat, hogy megtekinthesd a boltodat, az egyenlegedet, a Battle Pass-haladásodat és az értesítéseidet.
login-instructions-step-1 = **1.** Válaszd a **Bejelentkezés a Riotba** lehetőséget, majd jelentkezz be a Riot weboldalán.
login-instructions-step-2 = **2.** Bejelentkezés után üres oldal vagy hibaüzenet jelenhet meg. Ez normális. Hagyd nyitva a lapot.
login-instructions-step-3 = **3.** Másold ki a teljes URL-t a böngésződ címsorából.
login-instructions-step-4 = **4.** Válaszd az **URL beillesztése** lehetőséget, majd illeszd be a kimásolt URL-t a fiók összekapcsolásához.
login-security-notice = Csak az URL-t illeszd be. Soha ne oszd meg a jelszavadat vagy az ellenőrző kódjaidat.
login-source-notice = A BotFragg nyílt forráskódú: [BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) - lásd a [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md) fájlt az adatkezelésről. Ha hasznosnak találod a BotFraggot, adj egy csillagot a tárolónak.
login-button = Bejelentkezés a Riotba
login-paste-button = URL beillesztése
login-open-shop-button = Boltom megnyitása
login-account-limit = Legfeljebb { $max_accounts } fiókot kapcsolhatsz össze.
login-account-already-linked = Ez a Riot-fiók már egy másik Discord-felhasználóhoz van kapcsolva.
login-code-missing = Nem találom a bejelentkezési kódot. Másold ki a teljes URL-t a böngésző címsorából, és próbáld újra.
login-attempt-expired = Ez a bejelentkezési kísérlet lejárt. Újrapróbálkozáshoz futtasd a `/bejelentkezes` parancsot.
login-code-rejected = A Riot elutasította a bejelentkezési kódot. Lehet, hogy lejárt vagy már felhasználták.
login-nonce-mismatch = A bejelentkezési válasz nem ehhez a kísérlethez tartozik.
login-token-no-account = A Riot nem adott vissza fiókazonosítót.
login-account-details-unavailable = A Riot-fiók adatai jelenleg nem érhetők el.
login-account-details-missing = Nem sikerült betölteni a Riot-fiók adatait.
login-failed = Nem sikerült bejelentkezni. Próbáld újra a `/bejelentkezes` paranccsal.
login-success = Sikeresen bejelentkeztél **{ $username }** néven.

logout-account-not-found = Nem találom ezt a fiókot a kapcsolt fiókjaid között.
logout-success = Kijelentkeztél ebből a fiókból: **{ $username }**. Az értesítéseid és beállításaid megmaradtak.
deletedata-confirm-required = Az adataid végleges törléséhez állítsd a **megerosites** értékét **Igen** értékre.
deletedata-no-data = Nincs törölhető BotFragg-adatod. A parancsok üzemeltetési naplói legfeljebb { $days } napig maradnak meg. A moderációs bejegyzések, ha vannak, addig maradnak meg, amíg egy üzemeltető el nem távolítja őket.
deletedata-success = A fiókod adatai véglegesen törölve lettek. A parancsok üzemeltetési naplói legfeljebb { $days } napig maradnak meg. A moderációs bejegyzések, ha vannak, addig maradnak meg, amíg egy üzemeltető el nem távolítja őket.

battlepass-summary = **{ $act }** vége: { $timestamp }
battlepass-current-act = Aktuális felvonás
battlepass-current-tier = Aktuális szint
battlepass-next-reward = Következő jutalom
battlepass-completed = Teljesítetted a Battle Passt! A következő jutalmad egy jól megérdemelt szünet.
battlepass-unknown-reward = Ismeretlen jutalom
battlepass-radianite = Radianite
battlepass-reward-type-skin = Fegyverskin
battlepass-reward-type-buddy = Fegyvercharm
battlepass-reward-type-player-card = Játékoskártya
battlepass-reward-type-spray = Spray
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = Pénznem
battlepass-reward-type-finished = Befejezve
battlepass-reward-type-unknown = Ismeretlen
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = Küldetéseid
missions-empty = Nincsenek aktív küldetéseid.
missions-group-expires = { $kind } · Lejár: { $timestamp }
mission-group-daily = Napi küldetések
mission-group-weekly = Heti küldetések
mission-group-other = Küldetések
missions-details-unavailable = A küldetés részletei nem érhetők el
mission-default = Küldetés
missions-xp = { $xp } XP
missions-xp-unavailable = Az XP nem érhető el
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = A haladás nem érhető el

penalties-title = Meccskeresési büntetések
penalties-empty = **{ $player }** esetén nem található büntetés.
penalties-account = Fiók: **{ $player }**
penalties-expires = **Lejárat:** { $expiry }
penalties-games-remaining = **Hátralévő meccsek:** { $games }
penalties-platform-scope = **Hatály:** { $scope }
penalties-all-platforms = Minden platform
penalties-effects = **Hatások:** { $effects }
penalties-warning = **Figyelmeztetés:** { $warning }
penalties-warning-tier = { $tier }. szint
penalties-unknown-infraction = Ismeretlen szabálysértés
penalties-page-invalid = Ez a büntetési oldal érvénytelen.
penalties-effect-delayed-penalty = Késleltetett büntetés
penalties-effect-game-ban = Játékeltiltás
penalties-effect-queue-delay = Várakozási idő
penalties-effect-queue-restriction = Várólista-korlátozás
penalties-effect-ranked-rating-penalty = Rangértékelési büntetés
penalties-effect-riot-restriction = Riot-korlátozás
penalties-effect-riot-notification = Riot-értesítés
penalties-effect-xp-multiplier = XP-szorzó
penalties-effect-premier-restriction = Premier-korlátozás
penalties-effect-warning = Figyelmeztetés

settings-view-title = Beállításaid
settings-view-description = Válassz ki egy beállítást a be- vagy kikapcsolásához.
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    Az Igen bekapcsolja, a Nem kikapcsolja ezt a beállítást.
settings-updated = Mentve! **{ $setting }** → **{ $value }**
settings-unknown-setting = Ismeretlen beállítás.
setting-daily-shop = Küldd el a napi ajánlatokat privát üzenetben
setting-hide-ign = Játékbeli név elrejtése
setting-night-market-alerts = Szólj, ha egy skin a listámról megjelenik az Éjszakai Piacon
setting-share-shop = Mások is láthassák a boltomat a /bolt paranccsal

shop-user-not-sharing = Ez a felhasználó nincs regisztrálva, vagy nem osztotta meg a boltját.
shop-daily-header = **{ $username }** napi boltja (frissül: { $timestamp })
shop-night-market-header = **{ $username }** Éjszakai Piaca (véget ér: { $timestamp })
shop-night-market-summary = Teljes megtakarítás: { $currency } **{ $total }** · Legjobb kedvezmény: **{ $percent }%**
shop-accessory-header = **{ $username }** kiegészítőboltja (frissül: { $timestamp })
shop-night-market-button = Éjszakai Piac
shop-featured-bundles-button = Kiemelt csomagok
shop-accessory-button = Kiegészítőbolt
shop-skin-button = Skinbolt
shop-account-select-placeholder = Fiókváltás
shop-skin-select-placeholder = Válassz egy skint a videóinak megtekintéséhez
shop-available-until = Az ajánlat lejár { $timestamp }
shop-price-unavailable = Az ár nem érhető el
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = Kiemelt csomag
shop-control-invalid = Ez a vezérlő érvénytelen.
shop-bundle-selection-invalid = Ez a csomag már nem érhető el. Futtasd újra a `/csomagok` parancsot.
shop-featured-bundle-unavailable = Ez a csomag már nem érhető el.
shop-skin-selection-invalid = Ez a skin már nem érhető el. Futtasd újra a `/bolt` parancsot.
shop-skin-unavailable = Ez a skin már nem érhető el. Futtasd újra a `/bolt` parancsot.
shop-video-selection-invalid = Ez a videó már nem érhető el. Futtasd újra a `/bolt` parancsot.
skin-video-unavailable = Ez a videó már nem érhető el.
skin-no-variants = Ehhez a skinhez nem érhetők el szint- vagy chromavideók.
skin-variant-select-placeholder = Szint vagy chroma kiválasztása
skin-variant-prompt = Válassz szint- vagy chromavideót ehhez: { $skin }.
shop-account-selection-invalid = Ez a fiókválasztás érvénytelen.
shop-night-market-none = **Jelenleg nincs elérhető Éjszakai Piac.**
shop-accessory-all-owned = Jelenleg nincsenek elérhető kiegészítők.
skin-level = Szint
skin-chroma = Chroma

bundles-currently-featured = Az üzletben jelenleg kiemelt csomagok.
bundles-title = Kiemelt csomagok
bundles-none-featured = Jelenleg nincs kiemelt csomag.
bundles-select-placeholder = Csomag kiválasztása
bundles-price = Csomag ára: { $price }
bundles-omitted = { $count ->
    [one] { $count } további csomag nem jelenik meg.
   *[other] { $count } további csomag nem jelenik meg.
}
bundles-unmatched-items = { $count ->
    [one] A csomag { $count } eleme nem azonosítható.
   *[other] A csomag { $count } eleme nem azonosítható.
}
bundles-hidden-items = { $count ->
    [one] A csomag { $count } további eleme nem jelenik meg a Discord méretkorlátai miatt.
   *[other] A csomag { $count } további eleme nem jelenik meg a Discord méretkorlátai miatt.
}

balance-summary = Egyenleged
balance-vp = VALORANT-pont
balance-rp = Radianite-pont
balance-kc = Kingdom Credits

command-status-name = állapot
command-status-description = Megjeleníti a VALORANT-szolgáltatások állapotát egy régióban
option-status-region-name = régió
option-status-region-description = Ellenőrizendő régió (alapértelmezés: a fiókod régiója)
status-title = VALORANT állapot — { $region }
status-all-clear = Nem jelentettek aktív incidenst vagy karbantartást.
status-more = { $count ->
    [one] 1 további bejegyzés nincs megjelenítve.
   *[other] { $count } további bejegyzés nincs megjelenítve.
}

command-crosshair-name = celkereszt
command-crosshair-description = Nézd meg és másold ki a játékbeli célkeresztjeidet
command-crosshair-view-name = megtekintes
command-crosshair-view-description = Megmutatja a célkeresztprofilt, az exportkódot és az előnézetet
crosshair-title = Célkereszt — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = Válassz célkeresztprofilt
crosshair-current-profile = Jelenlegi profil
crosshair-more-profiles = További { $count } profil nem látható
crosshair-unavailable = A célkereszt-beállításokat nem sikerült betölteni. Próbáld újra később.
crosshair-share-button = Megosztás
crosshair-refresh-button = Frissítés
crosshair-share-preview-description = Pontosan ez jelenik meg ezen a csatornán.
crosshair-share-post = Közzététel
crosshair-share-cancel = Mégse
crosshair-share-success = Célkereszt megosztva.
crosshair-share-cancelled = Megosztás megszakítva.
crosshair-share-guild-only = Célkeresztet csak szervercsatornán lehet megosztani.
crosshair-share-no-permission = A BotFragg nem tud képeket közzétenni ezen a csatornán.
crosshair-share-cooldown = { $seconds } másodperc múlva újra megoszthatod a célkeresztet.
crosshair-share-failed = A célkeresztet nem sikerült megosztani.

command-profile-name = profil
command-profile-description = Megjelenít egy VALORANT-profilt
profile-unranked = Nem rangsorolt
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = Csúcs { $rank }
profile-level = Szint { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = Legutóbbi rangsorolt mérkőzések
profile-no-matches = Nincsenek legutóbbi mérkőzések
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = Rangsorolt

option-profile-user-name = felhasznalo
option-profile-user-description = A felhasználó, akinek a profilját meg szeretnéd nézni
profile-user-not-sharing = Ez a felhasználó nem osztja meg a profilját.
profile-user-login-expired = Ennek a felhasználónak újra be kell jelentkeznie a Riotba.
profile-user-not-registered = Ez a felhasználó nem kapcsolt Riot-fiókot.
setting-share-profile = Mások is láthassák a profilomat a /profil paranccsal
profile-cooldown = { $seconds } másodperc múlva megnézhetsz egy másik profilt.

command-loadout-name = felszerelés
command-loadout-description = Megmutatja a felszerelt VALORANT-skinjeidet
loadout-group-sidearms = Pisztolyok
loadout-group-smgs-shotguns = Géppisztolyok és sörétesek
loadout-group-rifles = Puskák
loadout-group-snipers-heavy = Mesterlövészek és nehézfegyverek
loadout-group-melee = Közelharc
loadout-group-other = Egyéb
loadout-empty = Nincs felszerelt tematikus skin
loadout-video-placeholder = Felszerelt skin megtekintése
loadout-video-selection-invalid = Ez a videó már nem érhető el. Válassz másikat a `/felszerelés` paranccsal.

# top.gg vote
command-vote-name = szavazz
command-vote-description = Szavazz a BotFraggra a top.gg-n
vote-description = Szavazz 12 óránként, hogy több játékos megtalálja a BotFraggot.
vote-not-configured = A szavazás nincs beállítva ehhez a bothoz.
join-vote = Szavazz a BotFraggra a top.gg-n, hogy több játékos megtalálja.
moderation-unbanned = Már nem vagy kitiltva a BotFragg használatából.
moderation-banned = Ki vagy tiltva a BotFragg használatából. Ha úgy gondolod, hogy ez hiba, lépj kapcsolatba a bot tulajdonosával.
