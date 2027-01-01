error-command-quota = Previše naredbi zaredom. Pokušaj ponovno { $timestamp }.
error-command-failed = Nisam uspio obraditi tvoj zahtjev. Pokušaj ponovno.
error-unexpected-failure = { error-command-failed }

    _Moj programer kaže da kod njega radi. Blago njemu._
error-bot-starting = Još se pokrećem. Pokušaj ponovno za trenutak.
error-not-registered = Najprije poveži svoj Riot račun naredbom `/prijava`.
error-account-unavailable = Ovaj račun više nije dostupan.
error-riot-auth-temporarily-unavailable = Riotova autentifikacija trenutačno nije dostupna. Pokušaj ponovno poslije.
error-riot-login-expired = Tvoja Riot sesija je istekla. Ponovno se prijavi naredbom `/prijava`.
error-riot-services-unavailable = Riotove usluge trenutačno nisu dostupne. Pokušaj ponovno poslije.

    _Kažnjava li Riot i svoje servere kad su AFK?_

common-direct-message = Privatna poruka
common-next = Sljedeće
common-no = Ne
common-none-listed = Nema navedenih stavki
common-not-specified = Nije navedeno
common-page-of = Stranica { $page } od { $pages }
common-previous = Prethodno
common-type = Vrsta
common-unavailable = Nije dostupno
common-unknown = Nepoznato
common-xp = XP
common-yes = Da

account-already-selected = **{ $username }** već je tvoj aktivni račun.
account-no-username = [Nema korisničkog imena]
account-not-found = Ne vidim taj račun među tvojim povezanim računima.
account-switched = Sad koristiš račun **{ $number }. { $username }**.
accounts-entry = { $number }. { $username }
accounts-none-left = Nemaš povezanih računa.
accounts-page = Stranica { $page }/{ $pages }
accounts-page-invalid = Ova stranica nije valjana.
accounts-title = Tvoji povezani računi

component-button-other-owner = Ovaj gumb pripada drugom korisniku. Pokreni naredbu samostalno.
component-button-unavailable = Ovaj gumb više nije dostupan.
component-select-other-owner = Ovaj izbornik pripada drugom korisniku.
component-select-unavailable = Ovaj izbornik više nije dostupan.

command-account-name = racun
command-account-description = Promijeni aktivni VALORANT račun
command-accounts-name = racuni
command-accounts-description = Prikaži povezane VALORANT račune
command-alert-name = obavijest
command-alert-description = Primaj privatnu poruku kada se skin pojavi u trgovini
command-alerts-name = obavijesti
command-alerts-description = Pregledaj i upravljaj obavijestima za skinove
command-balance-name = saldo
command-balance-description = Prikaži stanje VP-a, radianita i Kingdom kredita
command-battlepass-name = borbena-propusnica
command-battlepass-description = Prikaži napredak u borbenoj propusnici
command-botinfo-name = informacije
command-botinfo-description = Prikaži informacije o botu BotFragg
command-bundles-name = paketi
command-bundles-description = Prikaži pakete koji su trenutačno istaknuti u trgovini
command-deletedata-name = obrisi-podatke
command-deletedata-description = Trajno izbriši svoje BotFragg podatke
command-donate-description = Podrži razvoj BotFragga
command-help-name = pomoc
command-help-description = Prikaži dostupne BotFragg naredbe
command-links-name = poveznice
command-links-description = Prikaži službene BotFragg poveznice
command-login-name = prijava
command-login-description = Poveži svoj Riot račun
command-logout-name = odjava
command-logout-description = Odjavi račun bez brisanja obavijesti i postavki
command-missions-name = misije
command-missions-description = Prikaži dnevne i tjedne misije
command-nightmarket-name = nocna-trznica
command-nightmarket-description = Prikaži Noćnu tržnicu kada je dostupna
command-penalties-name = kazne
command-penalties-description = Prikaži kazne za pronalaženje meča
command-ping-name = ping
command-ping-description = Prikaži trenutačnu latenciju BotFragg-a
command-settings-name = postavke
command-settings-description = Pregledaj ili promijeni postavke
command-settings-set-name = uredi
command-settings-set-description = Promijeni postavku
command-settings-view-name = pregled
command-settings-view-description = Prikaži trenutačne postavke
command-shop-name = trgovina
command-shop-description = Prikaži dnevnu trgovinu
command-testalerts-name = testiraj-obavijesti
command-testalerts-description = Provjeri mogu li se obavijesti slati privatnom porukom

option-account-account-name = racun
option-alert-account-name = racun
option-alert-account-description = Odaberi jedan ili sve račune. Ostavi prazno za svoje postavke.
option-account-account-description = Povezani VALORANT račun na koji želiš prijeći
option-alert-skin-name = skin
option-alert-skin-description = Skin za koji želiš primati obavijesti
option-logout-account-name = racun
option-logout-account-description = Povezani VALORANT račun s kojeg se želiš odjaviti
option-deletedata-confirm-name = potvrdi
option-deletedata-confirm-description = Potvrdi trajno brisanje svojih podataka
option-settings-set-setting-name = postavka
option-settings-set-setting-description = Postavka koju želiš promijeniti
option-shop-user-name = korisnik
option-shop-user-description = Korisnik čiju dijeljenu trgovinu želiš pregledati

ping-title = 🏓 Pong
ping-websocket-latency = WebSocket latencija
ping-database-latency = Latencija baze podataka

botinfo-title = O { $name }
botinfo-description = BotFragg je VALORANT pomoćnik za pregled trgovine, stanja računa, napretka u borbenoj propusnici i obavijesti.
botinfo-recent-commits = Nedavni commitovi
botinfo-commits-unavailable = Povijest commitova trenutačno nije dostupna.
botinfo-no-commits = Nije pronađen nijedan commit.
botinfo-commit = Commit
botinfo-commit-date = { $timestamp }
botinfo-community = Zajednica
botinfo-servers = **Poslužitelji:** { $count }
botinfo-registered-users = **Registrirani korisnici:** { $count }
botinfo-members = **Članovi:** { $count }
botinfo-channels = **Kanali:** { $count }
botinfo-commands = **Naredbe:** { $count }
botinfo-software = Softver
botinfo-source-lines = **Retci izvornog koda:** { $count }
botinfo-python = **Python:** { $version }
botinfo-discord-py = **discord.py:** { $version }
botinfo-process = Proces
botinfo-os = **Operacijski sustav:** { $name }
botinfo-bot-uptime = **Vrijeme rada bota:** { $timestamp }
botinfo-system-uptime = **Vrijeme rada sustava:** { $timestamp }
botinfo-process-cpu = **CPU procesa:** { $value }{ $unit }
botinfo-memory = **Memorija:** { $value }{ $unit }

help-title = BotFragg pomoć
help-intro = Sve su naredbe dostupne kao slash naredbe (`/`).
help-command-entry = { $command } — { $description }
help-category-commands = { $category } naredbe
help-category-misc = Ostalo
help-category-valorant = VALORANT
links-title = 🔗 Poveznice
links-description = Upotrijebi gumbe u nastavku za pristup BotFragg resursima.
donate-title = 💜 Podrži BotFragg
donate-description = BotFragg je besplatan i otvorenog koda. Ako želiš podržati razvoj, odaberi jednu od opcija u nastavku.

link-invite = Pozovi BotFragg
link-support = Poslužitelj za podršku
link-vote = Glasaj za BotFragg
link-website = Web-stranica
link-github = GitHub repozitorij

staff-owner-only = Ova je naredba dostupna samo vlasniku bota.

dev-maintenance-title = Održavanje u tijeku
dev-maintenance-description = U tijeku je održavanje. Pokušaj ponovno malo kasnije.
dev-maintenance-reason = Razlog
dev-announcement-title = Novosti iz BotFragga
dev-announcement-read-button = Označi kao pročitano
dev-announcement-read = Označio sam poruku kao pročitanu.

alert-already-exists = Već imaš obavijest za **{ $skin }**.
alert-created = Javit ću ti kad se pojavi **{ $skin }**.
alert-control-invalid = Ova kontrola obavijesti nije valjana.
alert-no-longer-exists = Ova obavijest više ne postoji.
alert-page-invalid = Ova stranica obavijesti nije valjana.
alert-removed = Uklonio sam obavijest za **{ $skin }** s računa u nastavku.
alert-that-skin = ovaj skin
alert-unknown-skin = Nepoznat skin
alert-skin-not-found = Ne mogu pronaći taj skin. Pokušaj ga odabrati među prijedlozima.
alert-skin-no-longer-in-catalog = Ovaj skin više nije dostupan.
alert-test-message = Probna obavijest · **{ $username }** · **{ $skin }**
    Ponuda se mijenja { $timestamp }
alerts-empty = Nemaš aktivnih obavijesti.
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = Svi računi
setting-alert-all-accounts = Prema zadanim postavkama stvaraj obavijesti za sve povezane račune
settings-toggle-placeholder = Što želiš promijeniti?
daily-shop-disable-button = Isključi dnevne poruke o trgovini
daily-shop-disabled = Više ti neću slati dnevnu ponudu trgovine. Obavijesti za skinove ostaju iste.
alerts-title = Tvoje obavijesti
alerts-remove-button = Ukloni obavijest
alerts-credentials-expired = Riot sesija je istekla za račune u nastavku. Ponovno se prijavi na svaki račun kako bih mogao provjeravati trgovinu i slati ti obavijesti.
test-alerts-dm-failed = Ne mogu ti poslati privatnu poruku. Provjeri postavke privatnosti na Discordu i pokušaj ponovno.
test-alerts-sent = Poslao sam ti probnu poruku. Provjeri privatne poruke!
test-alerts-generic-message = Probna poruka je stigla! Barem u privatnim porukama ne promašujem.

alert-notification = **{ $skin }** je u dnevnoj ponudi trgovine na računu **{ $username }**! Ponuda se mijenja { $timestamp }.

alert-notification-night-market = **{ $skin }** je na Noćnoj tržnici na računu **{ $username }**! Ponuda završava { $timestamp }.

login-modal-title = Dovrši Riot prijavu
login-modal-label = URL za prijavu
login-modal-placeholder = Zalijepi URL iz preglednika
login-instructions-title = Prijava na Riot
login-instructions = Poveži svoj Riot račun za pregled trgovine, stanja računa, napretka u borbenoj propusnici i obavijesti.
login-instructions-step-1 = **1.** Odaberi **Prijava na Riot** i prijavi se na Riotovoj web-stranici.
login-instructions-step-2 = **2.** Nakon prijave može se prikazati prazna stranica ili pogreška. To je očekivano. Ostavi karticu otvorenom.
login-instructions-step-3 = **3.** Kopiraj cijeli URL iz adresne trake preglednika.
login-instructions-step-4 = **4.** Odaberi **Zalijepi URL** i zalijepi kopirani URL da dovršiš povezivanje.
login-security-notice = Zalijepi samo URL. Nikada ne dijeli lozinku ni verifikacijske kodove.
login-source-notice = BotFragg je otvorenog koda: [BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) - pogledajte [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md) kako se obrađuju vaši podaci. Ako vam je BotFragg koristan, razmislite o zvjezdici na repozitoriju.
login-button = Prijava na Riot
login-paste-button = Zalijepi URL
login-open-shop-button = Otvori moju trgovinu
login-account-limit = Možeš povezati najviše { $max_accounts } računa.
login-account-already-linked = Ovaj Riot račun već je povezan s drugim Discord korisnikom.
login-code-missing = Ne mogu pronaći kod za prijavu. Kopiraj cijeli URL iz adresne trake preglednika i pokušaj ponovno.
login-attempt-expired = Ova je prijava istekla. Pokreni `/prijava` za novi pokušaj.
login-code-rejected = Riot je odbio kod za prijavu. Možda je istekao ili je već upotrijebljen.
login-nonce-mismatch = Odgovor za prijavu ne odgovara ovom pokušaju.
login-token-no-account = Riot nije vratio identifikator računa.
login-account-details-unavailable = Podaci o Riot računu trenutačno nisu dostupni.
login-account-details-missing = Nije moguće učitati podatke o Riot računu.
login-failed = Prijava nije uspjela. Pokušaj ponovno naredbom `/prijava`.
login-success = Sad koristiš račun **{ $username }**.

logout-account-not-found = Ne vidim taj račun među tvojim povezanim računima.
logout-success = Odjavljen je račun **{ $username }**. Tvoje obavijesti i postavke su sačuvane.
deletedata-confirm-required = Postavi **potvrdi** na **Da** za trajno brisanje podataka.
deletedata-no-data = Nema BotFragg podataka za brisanje. Operativni zapisi naredbi čuvaju se do { $days } dana. Zapisi moderiranja, ako postoje, čuvaju se dok ih operater ne ukloni.
deletedata-success = Podaci tvog računa trajno su izbrisani. Operativni zapisi naredbi čuvaju se do { $days } dana. Zapisi moderiranja, ako postoje, čuvaju se dok ih operater ne ukloni.

battlepass-summary = **{ $act }** završava { $timestamp }
battlepass-current-act = Trenutačni čin
battlepass-current-tier = Trenutačna razina
battlepass-next-reward = Sljedeća nagrada
battlepass-completed = Borbena propusnica je dovršena! Sljedeća nagrada je zaslužena pauza.
battlepass-unknown-reward = Nepoznata nagrada
battlepass-radianite = Radianit
battlepass-reward-type-skin = Skin oružja
battlepass-reward-type-buddy = Privjesak za oružje
battlepass-reward-type-player-card = Kartica igrača
battlepass-reward-type-spray = Sprej
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = Valuta
battlepass-reward-type-finished = Dovršeno
battlepass-reward-type-unknown = Nepoznato
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = Tvoje misije
missions-empty = Nemaš aktivnih misija.
missions-group-expires = { $kind } · Istječe { $timestamp }
mission-group-daily = Dnevne misije
mission-group-weekly = Tjedne misije
mission-group-other = Misije
missions-details-unavailable = Pojedinosti misija nisu dostupne
mission-default = Misija
missions-xp = { $xp } XP
missions-xp-unavailable = XP nije dostupan
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = Napredak nije dostupan

penalties-title = Kazne za pronalaženje meča
penalties-empty = Nisu pronađene kazne za **{ $player }**.
penalties-account = Račun: **{ $player }**
penalties-expires = **Istječe:** { $expiry }
penalties-games-remaining = **Preostale igre:** { $games }
penalties-platform-scope = **Odnosi se na:** { $scope }
penalties-all-platforms = Sve platforme
penalties-effects = **Učinci:** { $effects }
penalties-warning = **Upozorenje:** { $warning }
penalties-warning-tier = Razina { $tier }
penalties-unknown-infraction = Nepoznat prekršaj
penalties-page-invalid = Ova stranica kazni nije valjana.
penalties-effect-delayed-penalty = Odgođena kazna
penalties-effect-game-ban = Zabrana igranja
penalties-effect-queue-delay = Odgoda reda čekanja
penalties-effect-queue-restriction = Ograničenje reda čekanja
penalties-effect-ranked-rating-penalty = Kazna za rang
penalties-effect-riot-restriction = Riotovo ograničenje
penalties-effect-riot-notification = Riotova obavijest
penalties-effect-xp-multiplier = Množitelj XP-a
penalties-effect-premier-restriction = Premier ograničenje
penalties-effect-warning = Upozorenje

settings-view-title = Tvoje postavke
settings-view-description = Odaberi postavku u izborniku da je uključiš ili isključiš.
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    Odaberi Da za uključivanje ili Ne za isključivanje.
settings-updated = Spremljeno! **{ $setting }** → **{ $value }**
settings-unknown-setting = Nepoznata postavka.
setting-daily-shop = Šalji mi dnevnu ponudu trgovine privatnom porukom
setting-hide-ign = Sakrij moje ime u igri
setting-night-market-alerts = Javi mi kad se skin s mojeg popisa pojavi na Noćnoj tržnici
setting-share-shop = Dopusti drugima da vide moju trgovinu naredbom /trgovina

shop-user-not-sharing = Ovaj korisnik nije registriran ili nije podijelio svoju trgovinu.
shop-daily-header = Dnevna trgovina korisnika **{ $username }** (obnavlja se { $timestamp })
shop-night-market-header = Noćna tržnica korisnika **{ $username }** (završava { $timestamp })
shop-night-market-summary = Ukupna ušteda: { $currency } **{ $total }** · Najbolji popust: **{ $percent }%**
shop-accessory-header = Trgovina dodacima korisnika **{ $username }** (obnavlja se { $timestamp })
shop-night-market-button = Noćna tržnica
shop-featured-bundles-button = Istaknuti paketi
shop-accessory-button = Trgovina dodacima
shop-skin-button = Trgovina skinovima
shop-account-select-placeholder = Promijeni račun
shop-skin-select-placeholder = Odaberi skin za pregled njegovih videozapisa
shop-available-until = Ponuda završava { $timestamp }
shop-price-unavailable = Cijena nije dostupna
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = Istaknuti paket
shop-control-invalid = Ova kontrola nije valjana.
shop-bundle-selection-invalid = Ovaj paket više nije dostupan. Ponovno pokreni `/paketi`.
shop-featured-bundle-unavailable = Ovaj paket više nije dostupan.
shop-skin-selection-invalid = Ovaj skin više nije dostupan. Ponovno pokreni `/trgovina`.
shop-skin-unavailable = Ovaj skin više nije dostupan. Ponovno pokreni `/trgovina`.
shop-video-selection-invalid = Ovaj videozapis više nije dostupan. Ponovno pokreni `/trgovina`.
skin-video-unavailable = Ovaj videozapis više nije dostupan.
skin-no-variants = Za ovaj skin nisu dostupni videozapisi razina ni varijanti.
skin-variant-select-placeholder = Odaberi razinu ili varijantu
skin-variant-prompt = Odaberi videozapis razine ili varijante za { $skin }.
shop-account-selection-invalid = Ovaj odabir računa nije valjan.
shop-night-market-none = **Noćna tržnica trenutačno nije dostupna.**
shop-accessory-all-owned = Trenutačno nema dostupnih dodataka.
skin-level = Razina
skin-chroma = Varijanta

bundles-currently-featured = Paketi koji su trenutačno istaknuti u trgovini.
bundles-title = Istaknuti paketi
bundles-none-featured = Trenutačno nema istaknutih paketa.
bundles-select-placeholder = Odaberi paket
bundles-price = Cijena paketa: { $price }
bundles-omitted = { $count ->
    [one] { $count } dodatni paket nije prikazan.
    [few] { $count } dodatna paketa nisu prikazana.
   *[other] Nije prikazano { $count } dodatnih paketa.
}
bundles-unmatched-items = { $count ->
    [one] { $count } stavka paketa nije prepoznata.
    [few] { $count } stavke paketa nisu prepoznate.
   *[other] Nije prepoznato { $count } stavki paketa.
}
bundles-hidden-items = { $count ->
    [one] { $count } dodatna stavka paketa nije prikazana zbog Discordovih ograničenja veličine.
    [few] { $count } dodatne stavke paketa nisu prikazane zbog Discordovih ograničenja veličine.
   *[other] Nije prikazano { $count } dodatnih stavki paketa zbog Discordovih ograničenja veličine.
}

balance-summary = Tvoje stanje
balance-vp = VALORANT bodovi
balance-rp = Radianit bodovi
balance-kc = Kingdom krediti

command-status-name = status
command-status-description = Prikazuje status VALORANT usluga za regiju
option-status-region-name = regija
option-status-region-description = Regija koju treba provjeriti (zadano je regija tvog računa)
status-title = Status VALORANT — { $region }
status-all-clear = Nisu prijavljeni aktivni incidenti ni održavanje.
status-more = { $count ->
    [one] 1 dodatni zapis nije prikazan.
    [few] { $count } dodatna zapisa nisu prikazana.
   *[other] Nije prikazano { $count } dodatnih zapisa.
}

command-crosshair-name = nisan
command-crosshair-description = Pogledaj i kopiraj svoje nišane iz igre
command-crosshair-view-name = prikazi
command-crosshair-view-description = Prikazuje profil nišana, kôd za izvoz i pregled
crosshair-title = Nišan — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = Odaberi profil nišana
crosshair-current-profile = Trenutačni profil
crosshair-more-profiles = { $count ->
    [one] Još { $count } profil nije prikazan
    [few] Još { $count } profila nisu prikazana
    *[other] Još { $count } profila nije prikazano
}
crosshair-unavailable = Postavke nišana nije moguće učitati. Pokušaj ponovno kasnije.
crosshair-share-button = Podijeli
crosshair-refresh-button = Osvježi
crosshair-share-preview-description = Točno ovo bit će objavljeno na ovom kanalu.
crosshair-share-post = Objavi
crosshair-share-cancel = Odustani
crosshair-share-success = Nišan je podijeljen.
crosshair-share-cancelled = Dijeljenje je otkazano.
crosshair-share-guild-only = Nišani se mogu dijeliti samo na kanalu poslužitelja.
crosshair-share-no-permission = BotFragg ne može objavljivati slike na ovom kanalu.
crosshair-share-cooldown = { $seconds ->
    [one] Pričekaj { $seconds } sekundu prije ponovnog dijeljenja.
    [few] Pričekaj { $seconds } sekunde prije ponovnog dijeljenja.
    *[other] Pričekaj { $seconds } sekundi prije ponovnog dijeljenja.
}
crosshair-share-failed = Nišan nije bilo moguće podijeliti.

command-profile-name = profil
command-profile-description = Prikazuje VALORANT profil
profile-unranked = Bez ranga
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = Vrh { $rank }
profile-level = Razina { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = Nedavne kompetitivne partije
profile-no-matches = Nema nedavnih mečeva
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = Kompetitivno

option-profile-user-name = korisnik
option-profile-user-description = Korisnik čiji profil želiš pregledati
profile-user-not-sharing = Taj korisnik ne dijeli svoj profil.
profile-user-login-expired = Taj se korisnik mora ponovno prijaviti na Riot.
profile-user-not-registered = Taj korisnik nije povezao Riot račun.
setting-share-profile = Dopusti drugima da vide moj profil naredbom /profil
profile-cooldown = { $seconds ->
    [one] Pričekaj { $seconds } sekundu prije pregleda drugog profila.
    [few] Pričekaj { $seconds } sekunde prije pregleda drugog profila.
    *[other] Pričekaj { $seconds } sekundi prije pregleda drugog profila.
}

command-loadout-name = oprema
command-loadout-description = Prikazuje tvoje opremljene VALORANT skinove
loadout-group-sidearms = Pištolji
loadout-group-smgs-shotguns = Automatske puške i sačmarice
loadout-group-rifles = Puške
loadout-group-snipers-heavy = Snajperi i teško oružje
loadout-group-melee = Blizina
loadout-group-other = Ostalo
loadout-empty = Nema opremljenih tematskih skinova
loadout-video-placeholder = Pregledaj opremljeni skin
loadout-video-selection-invalid = Ovaj video više nije dostupan. Odaberi drugi naredbom `/oprema`.

# top.gg vote
command-vote-name = glasaj
command-vote-description = Glasaj za BotFragg na top.gg
vote-description = Glasaj svakih 12 sati kako bi više igrača pronašlo BotFragg.
vote-not-configured = Glasanje nije postavljeno za ovog bota.
join-vote = Glasaj za BotFragg na top.gg kako bi ga više igrača pronašlo.
moderation-unbanned = Više nisi blokiran za korištenje BotFragga.
moderation-banned = Zabranjeno ti je korištenje BotFragga. Obrati se vlasniku bota ako misliš da je to greška.
