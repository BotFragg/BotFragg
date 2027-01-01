error-command-quota = Příliš mnoho příkazů za sebou. Zkus to znovu { $timestamp }.
error-command-failed = Žádost se mi nepodařilo vyřídit. Zkus to znovu.
error-unexpected-failure = { error-command-failed }

    _Můj vývojář říká, že u něj to funguje. Ten se má._
error-bot-starting = Ještě se spouštím. Zkus to za chvíli.
error-not-registered = Nejdřív propoj svůj účet Riot pomocí `/přihlásit`.
error-account-unavailable = Tento účet již není dostupný.
error-riot-auth-temporarily-unavailable = Ověření u Riot je momentálně nedostupné. Zkuste to prosím později.
error-riot-login-expired = Přihlášení k účtu Riot vypršelo. Přihlas se znovu pomocí `/přihlásit`.
error-riot-services-unavailable = Služby Riot jsou momentálně nedostupné. Zkuste to prosím později.

    _Dává Riot tresty za AFK i vlastním serverům?_

common-direct-message = Soukromá zpráva
common-next = Další
common-no = Ne
common-none-listed = Nic není uvedeno
common-not-specified = Neuvedeno
common-page-of = Strana { $page } z { $pages }
common-previous = Předchozí
common-type = Typ
common-unavailable = Nedostupné
common-unknown = Neznámé
common-xp = ZK
common-yes = Ano

account-already-selected = **{ $username }** je již váš aktivní účet.
account-no-username = [Bez uživatelského jména]
account-not-found = Tenhle účet mezi propojenými účty nevidím.
account-switched = Teď používáš účet **{ $number }. { $username }**.
accounts-entry = { $number }. { $username }
accounts-none-left = Nemáte žádné propojené účty.
accounts-page = Strana { $page }/{ $pages }
accounts-page-invalid = Neplatná strana.
accounts-title = Vaše propojené účty

component-button-other-owner = Toto tlačítko patří jinému uživateli. Spusťte příkaz sami.
component-button-unavailable = Toto tlačítko již není dostupné.
component-select-other-owner = Tato nabídka patří jinému uživateli.
component-select-unavailable = Tato nabídka již není dostupná.

command-account-name = účet
command-account-description = Přepnout aktivní účet VALORANT
command-accounts-name = účty
command-accounts-description = Zobrazit vaše propojené účty VALORANT
command-alert-name = hlídat
command-alert-description = Dostávat soukromou zprávu, když se skin objeví v obchodě
command-alerts-name = upozornění
command-alerts-description = Zobrazit a spravovat upozornění na skiny
command-balance-name = zůstatek
command-balance-description = Zobrazit vaše VP, body Radianite a královské kredity
command-battlepass-name = battlepass
command-battlepass-description = Zobrazit postup v battlepassu
command-botinfo-name = informace-o-botu
command-botinfo-description = Zobrazit informace o BotFragg
command-bundles-name = balíčky
command-bundles-description = Zobrazit balíčky aktuálně dostupné v obchodě
command-deletedata-name = smazat-data
command-deletedata-description = Trvale smazat vaše data v BotFragg
command-donate-description = Podpoř vývoj BotFragg
command-help-name = nápověda
command-help-description = Zobrazit dostupné příkazy BotFragg
command-links-name = odkazy
command-links-description = Zobrazit oficiální odkazy BotFragg
command-login-name = přihlásit
command-login-description = Propojit váš účet Riot
command-logout-name = odhlásit
command-logout-description = Odebrat přihlášení a ponechat upozornění a nastavení
command-missions-name = mise
command-missions-description = Zobrazit denní a týdenní mise
command-nightmarket-name = noční-trh
command-nightmarket-description = Zobrazit váš noční trh, pokud je dostupný
command-penalties-name = tresty
command-penalties-description = Zobrazit vaše postihy v matchmakingu
command-ping-name = ping
command-ping-description = Zobrazit aktuální odezvu BotFragg
command-settings-name = nastavení
command-settings-description = Zobrazit nebo změnit vaše nastavení
command-settings-set-name = nastavit
command-settings-set-description = Změnit nastavení
command-settings-view-name = zobrazit
command-settings-view-description = Zobrazit vaše aktuální nastavení
command-shop-name = obchod
command-shop-description = Zobrazit váš denní obchod
command-testalerts-name = testovat-upozornění
command-testalerts-description = Ověřit, zda lze doručit soukromé zprávy s upozorněními

option-account-account-name = účet
option-alert-account-name = účet
option-alert-account-description = Vyber jeden nebo všechny účty. Prázdné pole použije tvé nastavení.
option-account-account-description = Propojený účet VALORANT, na který se chcete přepnout
option-alert-skin-name = skin
option-alert-skin-description = Skin, na který chcete dostávat upozornění
option-logout-account-name = účet
option-logout-account-description = Propojený účet VALORANT, ze kterého se chcete odhlásit
option-deletedata-confirm-name = potvrdit
option-deletedata-confirm-description = Potvrdit trvalé smazání vašich dat
option-settings-set-setting-name = nastavení
option-settings-set-setting-description = Nastavení, které chcete změnit
option-shop-user-name = uživatel
option-shop-user-description = Uživatel, jehož sdílený obchod chcete zobrazit

ping-title = 🏓 Pong
ping-websocket-latency = Odezva WebSocketu
ping-database-latency = Odezva databáze

botinfo-title = Informace o botovi { $name }
botinfo-description = BotFragg vám pomáhá sledovat obchod VALORANT, zůstatek, postup v battlepassu a upozornění.
botinfo-recent-commits = Poslední změny
botinfo-commits-unavailable = Historie změn je momentálně nedostupná.
botinfo-no-commits = Nebyly nalezeny žádné změny.
botinfo-commit = Změna
botinfo-commit-date = { $timestamp }
botinfo-community = Komunita
botinfo-servers = **Servery:** { $count }
botinfo-registered-users = **Registrovaní uživatelé:** { $count }
botinfo-members = **Členové:** { $count }
botinfo-channels = **Kanály:** { $count }
botinfo-commands = **Příkazy:** { $count }
botinfo-software = Software
botinfo-source-lines = **Řádky zdrojového kódu:** { $count }
botinfo-python = **Python:** { $version }
botinfo-discord-py = **discord.py:** { $version }
botinfo-process = Proces
botinfo-os = **Operační systém:** { $name }
botinfo-bot-uptime = **Doba běhu bota:** { $timestamp }
botinfo-system-uptime = **Doba běhu systému:** { $timestamp }
botinfo-process-cpu = **Využití CPU procesem:** { $value }{ $unit }
botinfo-memory = **Paměť:** { $value }{ $unit }

help-title = Nápověda BotFragg
help-intro = Všechny příkazy jsou dostupné jako příkazy se lomítkem (`/`).
help-command-entry = { $command } — { $description }
help-category-commands = { $category } – příkazy
help-category-misc = Různé
help-category-valorant = VALORANT
links-title = 🔗 Odkazy
links-description = Tlačítky níže otevřete odkazy BotFragg.
donate-title = 💜 Podpoř BotFragg
donate-description = BotFragg je zdarma a má otevřený zdrojový kód. Pokud chceš podpořit vývoj, vyber si jednu z možností níže.

link-invite = Pozvat BotFragg
link-support = Podpůrný server
link-vote = Hlasovat pro BotFragg
link-website = Webová stránka
link-github = Repozitář na GitHubu

staff-owner-only = Tento příkaz je vyhrazen vlastníkovi bota.

dev-maintenance-title = Probíhá údržba
dev-maintenance-description = Právě probíhá údržba. Zkus to prosím za chvíli.
dev-maintenance-reason = Důvod
dev-announcement-title = Novinky od BotFragg
dev-announcement-read-button = Označit jako přečtené
dev-announcement-read = Zprávu jsem označil jako přečtenou.

alert-already-exists = Upozornění na **{ $skin }** už máš nastavené.
alert-created = Dám ti vědět, až se objeví **{ $skin }**.
alert-control-invalid = Toto ovládání upozornění není platné.
alert-no-longer-exists = Toto upozornění již neexistuje.
alert-page-invalid = Tato strana upozornění není platná.
alert-removed = Zrušil jsem upozornění na **{ $skin }** u účtu níže.
alert-that-skin = tento skin
alert-unknown-skin = Neznámý skin
alert-skin-not-found = Tenhle skin nemůžu najít. Zkus ho vybrat z nabídky.
alert-skin-no-longer-in-catalog = Tento skin již není dostupný.
alert-test-message = Zkušební upozornění · **{ $username }** · **{ $skin }**
    Nabídka se změní { $timestamp }
alerts-empty = Nemáte žádná aktivní upozornění.
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = Všechny účty
setting-alert-all-accounts = Ve výchozím nastavení vytvářet upozornění pro všechny propojené účty
settings-toggle-placeholder = Co chceš změnit?
daily-shop-disable-button = Vypnout denní zprávy o obchodě
daily-shop-disabled = Denní nabídku obchodu už ti posílat nebudu. Upozornění na skiny zůstávají beze změny.
alerts-title = Vaše upozornění
alerts-remove-button = Odebrat upozornění
alerts-credentials-expired = Přihlášení k účtům Riot níže vypršelo. Přihlas se znovu ke každému z nich, ať můžu kontrolovat obchod a posílat ti upozornění.
test-alerts-dm-failed = Nemůžu ti poslat soukromou zprávu. Zkontroluj nastavení soukromí na Discordu a zkus to znovu.
test-alerts-sent = Poslal jsem ti zkušební zprávu. Mrkni do soukromých zpráv!
test-alerts-generic-message = Testovací upozornění dorazilo! Aspoň v soukromých zprávách se trefím.

alert-notification = V denní nabídce obchodu na účtu **{ $username }** je **{ $skin }**! Nabídka se změní { $timestamp }.

alert-notification-night-market = Na Nočním trhu na účtu **{ $username }** je **{ $skin }**! Nabídka končí { $timestamp }.

login-modal-title = Dokončit přihlášení k Riot účtu
login-modal-label = Přihlašovací URL
login-modal-placeholder = Vložte URL z prohlížeče
login-instructions-title = Přihlášení k Riot účtu
login-instructions = Propojte svůj účet Riot a zobrazte si obchod, zůstatek, postup v battlepassu a upozornění.
login-instructions-step-1 = **1.** Vyberte **Přihlásit se k Riot účtu** a přihlaste se na webu Riot.
login-instructions-step-2 = **2.** Po přihlášení se může zobrazit prázdná stránka nebo chyba. Je to očekávané. Nechte kartu otevřenou.
login-instructions-step-3 = **3.** Zkopírujte celou URL z adresního řádku prohlížeče.
login-instructions-step-4 = **4.** Vyberte **Vložit URL** a vložte zkopírovanou URL pro dokončení propojení.
login-security-notice = Vložte pouze URL. Nikdy nesdělujte své heslo ani ověřovací kódy.
login-source-notice = BotFragg je open source: [BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) - viz [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md) pro informace o zpracování vašich dat. Pokud je vám BotFragg užitečný, zvažte hvězdičku u repozitáře.
login-button = Přihlásit se k Riot účtu
login-paste-button = Vložit URL
login-open-shop-button = Otevřít můj obchod
login-account-limit = Můžete propojit nejvýše { $max_accounts } účtů.
login-account-already-linked = Tento účet Riot je již propojen s jiným uživatelem Discordu.
login-code-missing = Nenašel jsem přihlašovací kód. Zkopíruj celou adresu URL z adresního řádku prohlížeče a zkus to znovu.
login-attempt-expired = Platnost tohoto pokusu o přihlášení vypršela. Zkuste to znovu pomocí příkazu `/přihlásit`.
login-code-rejected = Riot odmítl autorizační kód. Jeho platnost mohla vypršet nebo již byl použit.
login-nonce-mismatch = Odpověď z přihlášení neodpovídá tomuto pokusu.
login-token-no-account = Riot nevrátil identifikátor účtu.
login-account-details-unavailable = Podrobnosti o účtu Riot jsou momentálně nedostupné.
login-account-details-missing = Podrobnosti o účtu Riot se nepodařilo načíst.
login-failed = Přihlášení se nezdařilo. Zkus to znovu pomocí `/přihlásit`.
login-success = Teď používáš účet **{ $username }**.

logout-account-not-found = Tenhle účet mezi propojenými účty nevidím.
logout-success = Odhlásili jste se z účtu **{ $username }**. Vaše upozornění a nastavení zůstala zachována.
deletedata-confirm-required = Pro trvalé smazání dat nastavte **potvrdit** na **True**.
deletedata-no-data = Nemáte žádná data BotFragg, která by bylo možné smazat. Provozní záznamy příkazů se uchovávají až { $days } dní. Záznamy o moderaci, pokud existují, se uchovávají, dokud je operátor neodstraní.
deletedata-success = Data tvého účtu byla trvale smazána. Provozní záznamy příkazů se uchovávají až { $days } dní. Záznamy o moderaci, pokud existují, se uchovávají, dokud je operátor neodstraní.

battlepass-summary = **{ $act }** končí { $timestamp }
battlepass-current-act = Aktuální akt
battlepass-current-tier = Aktuální úroveň
battlepass-next-reward = Další odměna
battlepass-completed = Battlepass je hotový! Další odměnou je zasloužená pauza.
battlepass-unknown-reward = Neznámá odměna
battlepass-radianite = Radianit
battlepass-reward-type-skin = Skin zbraně
battlepass-reward-type-buddy = Přívěsek na zbraň
battlepass-reward-type-player-card = Karta hráče
battlepass-reward-type-spray = Sprej
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = Měna
battlepass-reward-type-finished = Dokončeno
battlepass-reward-type-unknown = Neznámé
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = Vaše mise
missions-empty = Nemáte žádné aktivní mise.
missions-group-expires = { $kind } · Vyprší { $timestamp }
mission-group-daily = Denní mise
mission-group-weekly = Týdenní mise
mission-group-other = Mise
missions-details-unavailable = Podrobnosti o misích nejsou dostupné
mission-default = Mise
missions-xp = { $xp } ZK
missions-xp-unavailable = ZK nejsou dostupné
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = Postup není dostupný

penalties-title = Postihy v matchmakingu
penalties-empty = Pro hráče **{ $player }** nebyly nalezeny žádné postihy.
penalties-account = Účet: **{ $player }**
penalties-expires = **Vyprší:** { $expiry }
penalties-games-remaining = **Zbývající zápasy:** { $games }
penalties-platform-scope = **Platí pro:** { $scope }
penalties-all-platforms = Všechny platformy
penalties-effects = **Důsledky:** { $effects }
penalties-warning = **Varování:** { $warning }
penalties-warning-tier = Úroveň { $tier }
penalties-unknown-infraction = Neznámé porušení pravidel
penalties-page-invalid = Tato strana trestů není platná.
penalties-effect-delayed-penalty = Odložený trest
penalties-effect-game-ban = Zákaz hraní
penalties-effect-queue-delay = Čekací doba ve frontě
penalties-effect-queue-restriction = Omezení fronty
penalties-effect-ranked-rating-penalty = Trest do hodnocení v hodnoceném režimu
penalties-effect-riot-restriction = Omezení od Riot
penalties-effect-riot-notification = Oznámení od Riot
penalties-effect-xp-multiplier = Násobitel ZK
penalties-effect-premier-restriction = Omezení režimu Premier
penalties-effect-warning = Varování

settings-view-title = Vaše nastavení
settings-view-description = Vyber níže nastavení, které chceš zapnout nebo vypnout.
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    Vyber Ano pro zapnutí nebo Ne pro vypnutí.
settings-updated = Hotovo! **{ $setting }** → **{ $value }**
settings-unknown-setting = Neznámé nastavení.
setting-daily-shop = Posílat mi denní nabídku obchodu soukromou zprávou
setting-hide-ign = Skrýt mé herní jméno
setting-night-market-alerts = Upozornit mě, když se skin z mého seznamu objeví na Nočním trhu
setting-share-shop = Povolit ostatním zobrazit můj obchod pomocí /obchod

shop-user-not-sharing = Tento uživatel není registrován nebo svůj obchod nesdílí.
shop-daily-header = Denní obchod hráče **{ $username }** (obnoví se { $timestamp })
shop-night-market-header = Noční trh hráče **{ $username }** (končí { $timestamp })
shop-night-market-summary = Celková úspora: { $currency } **{ $total }** · Nejlepší sleva: **{ $percent }%**
shop-accessory-header = Obchod s doplňky hráče **{ $username }** (obnoví se { $timestamp })
shop-night-market-button = Noční trh
shop-featured-bundles-button = Doporučené balíčky
shop-accessory-button = Obchod s doplňky
shop-skin-button = Obchod se skiny
shop-account-select-placeholder = Přepnout účet
shop-skin-select-placeholder = Vyberte skin a zobrazte si jeho videa
shop-available-until = Nabídka končí { $timestamp }
shop-price-unavailable = Cena není dostupná
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = Doporučený balíček
shop-control-invalid = Toto ovládání není platné.
shop-bundle-selection-invalid = Tento balíček již není dostupný. Znovu spusťte příkaz `/balíčky`.
shop-featured-bundle-unavailable = Tento balíček již není dostupný.
shop-skin-selection-invalid = Tento skin již není dostupný. Znovu spusťte příkaz `/obchod`.
shop-skin-unavailable = Tento skin již není dostupný. Znovu spusťte příkaz `/obchod`.
shop-video-selection-invalid = Toto video již není dostupné. Znovu spusťte příkaz `/obchod`.
skin-video-unavailable = Toto video již není dostupné.
skin-no-variants = Pro tento skin nejsou dostupná žádná videa s úrovněmi ani variantami chroma.
skin-variant-select-placeholder = Vyberte úroveň nebo variantu chroma
skin-variant-prompt = Vyberte video úrovně nebo chroma varianty pro { $skin }.
shop-account-selection-invalid = Tento výběr účtu není platný.
shop-night-market-none = **Momentálně není dostupný žádný noční trh.**
shop-accessory-all-owned = Momentálně nejsou k dispozici žádné doplňky.
skin-level = Úroveň
skin-chroma = Chroma varianta

bundles-currently-featured = Balíčky aktuálně dostupné v obchodě.
bundles-title = Doporučené balíčky
bundles-none-featured = Momentálně nejsou dostupné žádné doporučené balíčky.
bundles-select-placeholder = Vyberte balíček
bundles-price = Cena balíčku: { $price }
bundles-omitted = { $count ->
    [one] 1 další balíček se nezobrazuje.
    [few] { $count } další balíčky se nezobrazují.
    [many] Dalších { $count } balíčků se nezobrazuje.
   *[other] Dalších { $count } balíčků se nezobrazuje.
}
bundles-unmatched-items = { $count ->
    [one] 1 položku balíčku se nepodařilo identifikovat.
    [few] { $count } položky balíčku se nepodařilo identifikovat.
    [many] { $count } položek balíčku se nepodařilo identifikovat.
   *[other] { $count } položek balíčku se nepodařilo identifikovat.
}
bundles-hidden-items = { $count ->
    [one] 1 další položka balíčku se kvůli limitům Discordu nezobrazuje.
    [few] { $count } další položky balíčku se kvůli limitům Discordu nezobrazují.
    [many] Dalších { $count } položek balíčku se kvůli limitům Discordu nezobrazuje.
   *[other] Dalších { $count } položek balíčku se kvůli limitům Discordu nezobrazuje.
}

balance-summary = Váš zůstatek
balance-vp = VALORANT Points
balance-rp = Radianite Points
balance-kc = Královské kredity

command-status-name = stav
command-status-description = Zobrazí stav služeb VALORANT pro region
option-status-region-name = region
option-status-region-description = Region ke kontrole (výchozí je region účtu)
status-title = Stav VALORANT — { $region }
status-all-clear = Nejsou hlášeny žádné aktivní incidenty ani údržba.
status-more = { $count ->
    [one] 1 další záznam se nezobrazuje.
    [few] { $count } další záznamy se nezobrazují.
    [many] Dalších { $count } záznamů se nezobrazuje.
   *[other] Dalších { $count } záznamů se nezobrazuje.
}

command-crosshair-name = zamerovac
command-crosshair-description = Zobraz a zkopíruj své zaměřovače ze hry
command-crosshair-view-name = zobrazit
command-crosshair-view-description = Zobraz profil zaměřovače, exportní kód a náhled
crosshair-title = Zaměřovač — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = Vyber profil zaměřovače
crosshair-current-profile = Aktuální profil
crosshair-more-profiles = { $count ->
    [one] Další { $count } profil se nezobrazuje
    [few] Další { $count } profily se nezobrazují
    *[other] Dalších { $count } profilů se nezobrazuje
}
crosshair-unavailable = Nastavení zaměřovače se nepodařilo načíst. Zkus to později.
crosshair-share-button = Sdílet
crosshair-refresh-button = Obnovit
crosshair-share-preview-description = Přesně toto bude zveřejněno v tomto kanálu.
crosshair-share-post = Zveřejnit
crosshair-share-cancel = Zrušit
crosshair-share-success = Zaměřovač byl sdílen.
crosshair-share-cancelled = Sdílení zrušeno.
crosshair-share-guild-only = Zaměřovače lze sdílet pouze v kanálu serveru.
crosshair-share-no-permission = BotFragg nemůže v tomto kanálu zveřejňovat obrázky.
crosshair-share-cooldown = { $seconds ->
    [one] Znovu můžeš sdílet za { $seconds } sekundu.
    [few] Znovu můžeš sdílet za { $seconds } sekundy.
    *[other] Znovu můžeš sdílet za { $seconds } sekund.
}
crosshair-share-failed = Zaměřovač se nepodařilo sdílet.

command-profile-name = profil
command-profile-description = Zobrazí profil VALORANT
profile-unranked = Bez hodnocení
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = Maximum { $rank }
profile-level = Úroveň { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = Poslední soutěžní zápasy
profile-no-matches = Žádné poslední zápasy
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = Soutěžní

option-profile-user-name = uživatel
option-profile-user-description = Uživatel, jehož profil chcete zobrazit
profile-user-not-sharing = Tento uživatel nesdílí svůj profil.
profile-user-login-expired = Tento uživatel se musí znovu přihlásit k Riotu.
profile-user-not-registered = Tento uživatel nemá propojený účet Riot.
setting-share-profile = Povolit ostatním zobrazit můj profil pomocí /profil
profile-cooldown = { $seconds ->
    [one] Další profil si můžeš prohlédnout za { $seconds } sekundu.
    [few] Další profil si můžeš prohlédnout za { $seconds } sekundy.
    *[other] Další profil si můžeš prohlédnout za { $seconds } sekund.
}

command-loadout-name = výbava
command-loadout-description = Zobrazí tvé vybavené skiny ve VALORANT
loadout-group-sidearms = Pistole
loadout-group-smgs-shotguns = Samopaly a brokovnice
loadout-group-rifles = Pušky
loadout-group-snipers-heavy = Odstřelovací a těžké zbraně
loadout-group-melee = Na blízko
loadout-group-other = Ostatní
loadout-empty = Nemáš vybavené žádné tématické skiny
loadout-video-placeholder = Prohlédnout vybavený skin
loadout-video-selection-invalid = Tohle video už není dostupné. Vyber jiné pomocí `/výbava`.

# top.gg vote
command-vote-name = hlasuj
command-vote-description = Hlasuj pro BotFragg na top.gg
vote-description = Hlasuj každých 12 hodin a pomoz více hráčům najít BotFragg.
vote-not-configured = Hlasování není pro tohoto bota nastaveno.
join-vote = Hlasuj pro BotFragg na top.gg, aby ho našlo více hráčů.
moderation-unbanned = Již nejste zablokováni v používání BotFragg.
moderation-banned = Máte zákaz používat BotFragg. Pokud si myslíte, že jde o omyl, kontaktujte vlastníka bota.
