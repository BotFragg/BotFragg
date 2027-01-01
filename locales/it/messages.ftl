error-command-quota = Hai usato troppi comandi di seguito. Riprova { $timestamp }.
error-command-failed = Non sono riuscito a completare la richiesta. Riprova.
error-unexpected-failure = { error-command-failed }

    _Il mio dev dice che sul suo PC funziona. Beato il suo PC._
error-bot-starting = Mi sto ancora avviando. Riprova tra un attimo.
error-not-registered = Prima collega il tuo account Riot con `/accedi`.
error-account-unavailable = Questo account non è più disponibile.
error-riot-auth-temporarily-unavailable = L’autenticazione Riot non è al momento disponibile. Riprova più tardi.
error-riot-login-expired = La tua sessione Riot è scaduta. Accedi di nuovo con `/accedi`.
error-riot-services-unavailable = I servizi Riot non sono al momento disponibili. Riprova più tardi.

    _Riot penalizza anche i suoi server quando vanno AFK?_

common-direct-message = Messaggio privato
common-next = Avanti
common-no = No
common-none-listed = Nessun elemento nell’elenco
common-not-specified = Non specificato
common-page-of = Pagina { $page } di { $pages }
common-previous = Indietro
common-type = Tipo
common-unavailable = Non disponibile
common-unknown = Sconosciuto
common-xp = XP
common-yes = Sì

account-already-selected = **{ $username }** è già il tuo account attivo.
account-no-username = [Nome utente assente]
account-not-found = Non ho trovato questo account tra quelli collegati.
account-switched = Ora stai usando **{ $number }. { $username }**.
accounts-entry = { $number }. { $username }
accounts-none-left = Non hai account collegati.
accounts-page = Pagina { $page }/{ $pages }
accounts-page-invalid = Questa pagina non è valida.
accounts-title = I tuoi account collegati

component-button-other-owner = Questo pulsante appartiene a un altro utente. Esegui il comando tu.
component-button-unavailable = Questo pulsante non è più disponibile.
component-select-other-owner = Questo menu appartiene a un altro utente.
component-select-unavailable = Questo menu non è più disponibile.

command-account-name = account
command-account-description = Cambia il tuo account VALORANT attivo
command-accounts-name = account-collegati
command-accounts-description = Visualizza i tuoi account VALORANT collegati
command-alert-name = avviso
command-alert-description = Ricevi un messaggio privato quando una skin appare nel tuo negozio
command-alerts-name = avvisi
command-alerts-description = Visualizza e gestisci gli avvisi per gli skin
command-balance-name = saldo
command-balance-description = Visualizza i tuoi VP, i Punti Radianite e i Crediti Kingdom
command-battlepass-name = pass-battaglia
command-battlepass-description = Visualizza i tuoi progressi nel pass battaglia
command-botinfo-name = info
command-botinfo-description = Visualizza le informazioni su BotFragg
command-bundles-name = pacchetti
command-bundles-description = Visualizza i pacchetti attualmente in evidenza nel negozio
command-deletedata-name = elimina-dati
command-deletedata-description = Elimina definitivamente i tuoi dati BotFragg
command-donate-description = Sostieni lo sviluppo di BotFragg
command-help-name = aiuto
command-help-description = Visualizza i comandi BotFragg disponibili
command-links-name = link
command-links-description = Visualizza i link ufficiali di BotFragg
command-login-name = accedi
command-login-description = Collega il tuo account Riot
command-logout-name = disconnetti
command-logout-description = Disconnetti il tuo account senza eliminare avvisi e impostazioni
command-missions-name = missioni
command-missions-description = Visualizza le missioni giornaliere e settimanali
command-nightmarket-name = mercato-notturno
command-nightmarket-description = Visualizza il tuo Mercato Notturno quando è disponibile
command-penalties-name = penalita
command-penalties-description = Visualizza le tue penalità di matchmaking
command-ping-name = ping
command-ping-description = Visualizza la latenza attuale di BotFragg
command-settings-name = impostazioni
command-settings-description = Visualizza o modifica le impostazioni
command-settings-set-name = modifica
command-settings-set-description = Modifica un’impostazione
command-settings-view-name = visualizza
command-settings-view-description = Visualizza le tue impostazioni attuali
command-shop-name = negozio
command-shop-description = Visualizza il tuo negozio giornaliero
command-testalerts-name = prova-avvisi
command-testalerts-description = Verifica se è possibile inviare gli avvisi tramite messaggio privato

option-account-account-name = account
option-alert-account-name = account
option-alert-account-description = Scegli un account o tutti. Lascia vuoto per usare le tue impostazioni.
option-account-account-description = Account VALORANT collegato a cui vuoi passare
option-alert-skin-name = skin
option-alert-skin-description = Skin per cui vuoi ricevere un avviso
option-logout-account-name = account
option-logout-account-description = Account VALORANT collegato da disconnettere
option-deletedata-confirm-name = conferma
option-deletedata-confirm-description = Conferma l’eliminazione definitiva dei tuoi dati
option-settings-set-setting-name = impostazione
option-settings-set-setting-description = Impostazione da modificare
option-shop-user-name = utente
option-shop-user-description = Utente di cui vuoi visualizzare il negozio condiviso

ping-title = 🏓 Pong
ping-websocket-latency = Latenza WebSocket
ping-database-latency = Latenza del database

botinfo-title = Informazioni su { $name }
botinfo-description = BotFragg è un assistente per VALORANT che ti permette di controllare il negozio, il saldo, i progressi nel pass battaglia e gli avvisi.
botinfo-recent-commits = Commit recenti
botinfo-commits-unavailable = La cronologia dei commit non è al momento disponibile.
botinfo-no-commits = Nessun commit trovato.
botinfo-commit = Commit
botinfo-commit-date = { $timestamp }
botinfo-community = Community
botinfo-servers = **Server:** { $count }
botinfo-registered-users = **Utenti registrati:** { $count }
botinfo-members = **Membri:** { $count }
botinfo-channels = **Canali:** { $count }
botinfo-commands = **Comandi:** { $count }
botinfo-software = Software
botinfo-source-lines = **Righe di codice:** { $count }
botinfo-python = **Python:** { $version }
botinfo-discord-py = **discord.py:** { $version }
botinfo-process = Processo
botinfo-os = **Sistema operativo:** { $name }
botinfo-bot-uptime = **Tempo di attività del bot:** { $timestamp }
botinfo-system-uptime = **Tempo di attività del sistema:** { $timestamp }
botinfo-process-cpu = **CPU del processo:** { $value }{ $unit }
botinfo-memory = **Memoria:** { $value }{ $unit }

help-title = Guida di BotFragg
help-intro = Tutti i comandi sono disponibili come comandi slash (`/`).
help-command-entry = { $command } — { $description }
help-category-commands = Comandi { $category }
help-category-misc = Varie
help-category-valorant = VALORANT
links-title = 🔗 Link
links-description = Usa i pulsanti qui sotto per accedere alle risorse di BotFragg.
donate-title = 💜 Sostieni BotFragg
donate-description = BotFragg è gratuito e open source. Se vuoi sostenere il progetto, scegli una delle opzioni qui sotto.

link-invite = Invita BotFragg
link-support = Server di supporto
link-vote = Vota per BotFragg
link-website = Sito web
link-github = Repository GitHub

staff-owner-only = Questo comando è riservato al proprietario del bot.

dev-maintenance-title = Manutenzione in corso
dev-maintenance-description = Sono in manutenzione. Riprova tra poco.
dev-maintenance-reason = Motivo
dev-announcement-title = Novità da BotFragg
dev-announcement-read-button = Segna come letto
dev-announcement-read = Fatto! Ho segnato il messaggio come letto.

alert-already-exists = Hai già un avviso per **{ $skin }**.
alert-created = Ti avviserò quando sarà disponibile **{ $skin }**.
alert-control-invalid = Questo controllo dell’avviso non è valido.
alert-no-longer-exists = Questo avviso non esiste più.
alert-page-invalid = Questa pagina degli avvisi non è valida.
alert-removed = Ho rimosso l’avviso per **{ $skin }** dall’account qui sotto.
alert-that-skin = questa skin
alert-unknown-skin = Skin sconosciuta
alert-skin-not-found = Non ho trovato questa skin. Prova a sceglierne una tra i suggerimenti.
alert-skin-no-longer-in-catalog = Questa skin non è più disponibile.
alert-test-message = Avviso di prova · **{ $username }** · **{ $skin }**
    Il negozio si aggiorna { $timestamp }
alerts-empty = Non hai avvisi attivi.
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = Tutti gli account
setting-alert-all-accounts = Crea i nuovi avvisi per tutti i miei account collegati per impostazione predefinita
settings-toggle-placeholder = Cosa vuoi cambiare?
daily-shop-disable-button = Disattiva i messaggi giornalieri del negozio
daily-shop-disabled = Non ti invierò più il negozio giornaliero in privato. Gli avvisi per le skin restano invariati.
alerts-title = I tuoi avvisi
alerts-remove-button = Rimuovi avviso
alerts-credentials-expired = La sessione Riot è scaduta per gli account qui sotto. Accedi di nuovo a ciascuno per permettermi di controllare il negozio e inviarti gli avvisi.
test-alerts-dm-failed = Non sono riuscito a inviarti un messaggio privato. Controlla le impostazioni della privacy di Discord e riprova.
test-alerts-sent = Ti ho inviato un messaggio di prova. Controlla i tuoi messaggi privati!
test-alerts-generic-message = Messaggio di prova arrivato! A quanto pare, nei DM ho una mira migliore.

alert-notification = Trovi **{ $skin }** nel negozio giornaliero di **{ $username }**! Il negozio si aggiorna { $timestamp }.

alert-notification-night-market = Trovi **{ $skin }** nel Mercato Notturno di **{ $username }**! L’offerta termina { $timestamp }.

login-modal-title = Completa l’accesso a Riot
login-modal-label = URL di accesso
login-modal-placeholder = Incolla l’URL dal browser
login-instructions-title = Accedi a Riot
login-instructions = Collega il tuo account Riot per visualizzare il negozio, il saldo, i progressi nel pass battaglia e gli avvisi.
login-instructions-step-1 = **1.** Seleziona **Accedi a Riot** ed effettua l’accesso sul sito di Riot.
login-instructions-step-2 = **2.** Dopo l’accesso potrebbe apparire una pagina vuota o un errore. È normale. Lascia aperta la scheda.
login-instructions-step-3 = **3.** Copia l’URL completo dalla barra degli indirizzi del browser.
login-instructions-step-4 = **4.** Seleziona **Incolla URL** e incolla l’URL copiato per completare il collegamento.
login-security-notice = Incolla solo l’URL. Non condividere mai la password o i codici di verifica.
login-source-notice = BotFragg è open source: [BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) - vedi [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md) per sapere come vengono trattati i tuoi dati. Se BotFragg ti è utile, valuta di mettere una stella al repository.
login-button = Accedi a Riot
login-paste-button = Incolla URL
login-open-shop-button = Apri il mio negozio
login-account-limit = Puoi collegare al massimo { $max_accounts } account.
login-account-already-linked = Questo account Riot è già collegato a un altro utente Discord.
login-code-missing = Non ho trovato il codice di accesso. Copia l’URL completo dalla barra degli indirizzi e riprova.
login-attempt-expired = Questa procedura di accesso è scaduta. Esegui `/accedi` per riprovare.
login-code-rejected = Riot ha rifiutato il codice di accesso. Potrebbe essere scaduto o già utilizzato.
login-nonce-mismatch = La risposta di accesso non corrisponde a questa procedura.
login-token-no-account = Riot non ha restituito un identificativo dell’account.
login-account-details-unavailable = I dettagli dell’account Riot non sono al momento disponibili.
login-account-details-missing = Non è stato possibile caricare i dettagli dell’account Riot.
login-failed = Non sono riuscito a farti accedere. Riprova con `/accedi`.
login-success = Hai effettuato l’accesso come **{ $username }**.

logout-account-not-found = Non ho trovato questo account tra quelli collegati.
logout-success = Hai disconnesso **{ $username }**. I tuoi avvisi e le tue impostazioni sono stati conservati.
deletedata-confirm-required = Imposta **conferma** su **Sì** per eliminare definitivamente i tuoi dati.
deletedata-no-data = Non ci sono dati BotFragg da eliminare. I log operativi dei comandi vengono conservati fino a { $days } giorni. I registri di moderazione, se presenti, vengono conservati finché un operatore non li rimuove.
deletedata-success = I dati del tuo account sono stati eliminati definitivamente. I log operativi dei comandi vengono conservati fino a { $days } giorni. I registri di moderazione, se presenti, vengono conservati finché un operatore non li rimuove.

battlepass-summary = **{ $act }** termina il { $timestamp }
battlepass-current-act = Atto attuale
battlepass-current-tier = Livello attuale
battlepass-next-reward = Prossima ricompensa
battlepass-completed = Pass battaglia completato! Hai sbloccato una pausa più che meritata.
battlepass-unknown-reward = Ricompensa sconosciuta
battlepass-radianite = Radianite
battlepass-reward-type-skin = Skin per armi
battlepass-reward-type-buddy = Accessorio per armi
battlepass-reward-type-player-card = Carta giocatore
battlepass-reward-type-spray = Spray
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = Valuta
battlepass-reward-type-finished = Completato
battlepass-reward-type-unknown = Sconosciuto
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = Le tue missioni
missions-empty = Non hai missioni attive.
missions-group-expires = { $kind } · Scade il { $timestamp }
mission-group-daily = Missioni giornaliere
mission-group-weekly = Missioni settimanali
mission-group-other = Missioni
missions-details-unavailable = Dettagli delle missioni non disponibili
mission-default = Missione
missions-xp = { $xp } XP
missions-xp-unavailable = XP non disponibile
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = Progressi non disponibili

penalties-title = Penalità di matchmaking
penalties-empty = Non sono state trovate penalità per **{ $player }**.
penalties-account = Account: **{ $player }**
penalties-expires = **Scadenza:** { $expiry }
penalties-games-remaining = **Partite rimanenti:** { $games }
penalties-platform-scope = **Si applica a:** { $scope }
penalties-all-platforms = Tutte le piattaforme
penalties-effects = **Effetti:** { $effects }
penalties-warning = **Avviso:** { $warning }
penalties-warning-tier = Livello { $tier }
penalties-unknown-infraction = Infrazione sconosciuta
penalties-page-invalid = Questa pagina delle penalità non è valida.
penalties-effect-delayed-penalty = Penalità differita
penalties-effect-game-ban = Ban dal gioco
penalties-effect-queue-delay = Attesa in coda
penalties-effect-queue-restriction = Restrizione della coda
penalties-effect-ranked-rating-penalty = Penalità al punteggio classificato
penalties-effect-riot-restriction = Restrizione Riot
penalties-effect-riot-notification = Notifica Riot
penalties-effect-xp-multiplier = Moltiplicatore XP
penalties-effect-premier-restriction = Restrizione Premier
penalties-effect-warning = Avviso

settings-view-title = Le tue impostazioni
settings-view-description = Scegli un’opzione qui sotto per attivarla o disattivarla.
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    Scegli Sì per attivare questa opzione o No per disattivarla.
settings-updated = Fatto! **{ $setting }** → **{ $value }**
settings-unknown-setting = Impostazione sconosciuta.
setting-daily-shop = Ricevere il negozio giornaliero in privato
setting-hide-ign = Nascondi il mio nome di gioco
setting-night-market-alerts = Avvisami se una skin che cerco appare nel Mercato Notturno
setting-share-shop = Consentire agli altri di vedere il mio negozio con /negozio

shop-user-not-sharing = Questo utente non è registrato o non ha condiviso il proprio negozio.
shop-daily-header = Negozio giornaliero di **{ $username }** (si aggiorna il { $timestamp })
shop-night-market-header = Mercato Notturno di **{ $username }** (termina il { $timestamp })
shop-night-market-summary = Risparmio totale: { $currency } **{ $total }** · Miglior sconto: **{ $percent }%**
shop-accessory-header = Negozio accessori di **{ $username }** (si aggiorna il { $timestamp })
shop-night-market-button = Mercato Notturno
shop-featured-bundles-button = Pacchetti in evidenza
shop-accessory-button = Negozio accessori
shop-skin-button = Negozio skin
shop-account-select-placeholder = Cambia account
shop-skin-select-placeholder = Seleziona una skin per visualizzarne i video
shop-available-until = L’offerta termina { $timestamp }
shop-price-unavailable = Prezzo non disponibile
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = Pacchetto in evidenza
shop-control-invalid = Questo controllo non è valido.
shop-bundle-selection-invalid = Questo pacchetto non è più disponibile. Esegui di nuovo `/pacchetti`.
shop-featured-bundle-unavailable = Questo pacchetto non è più disponibile.
shop-skin-selection-invalid = Questa skin non è più disponibile. Esegui di nuovo `/negozio`.
shop-skin-unavailable = Questa skin non è più disponibile. Esegui di nuovo `/negozio`.
shop-video-selection-invalid = Questo video non è più disponibile. Esegui di nuovo `/negozio`.
skin-video-unavailable = Questo video non è più disponibile.
skin-no-variants = Per questa skin non sono disponibili video di livelli o varianti.
skin-variant-select-placeholder = Seleziona un livello o una variante
skin-variant-prompt = Seleziona un video di livello o variante per { $skin }.
shop-account-selection-invalid = Questa selezione dell’account non è valida.
shop-night-market-none = **Il Mercato Notturno non è al momento disponibile.**
shop-accessory-all-owned = Al momento non ci sono accessori disponibili.
skin-level = Livello
skin-chroma = Variante

bundles-currently-featured = Pacchetti attualmente in evidenza nel negozio.
bundles-title = Pacchetti in evidenza
bundles-none-featured = Al momento non ci sono pacchetti in evidenza.
bundles-select-placeholder = Seleziona un pacchetto
bundles-price = Prezzo del pacchetto: { $price }
bundles-omitted = { $count ->
    [one] { $count } pacchetto aggiuntivo non mostrato.
   *[other] { $count } pacchetti aggiuntivi non mostrati.
}
bundles-unmatched-items = { $count ->
    [one] { $count } elemento del pacchetto non identificato.
   *[other] { $count } elementi del pacchetto non identificati.
}
bundles-hidden-items = { $count ->
    [one] { $count } elemento aggiuntivo del pacchetto non mostrato a causa dei limiti di Discord.
   *[other] { $count } elementi aggiuntivi del pacchetto non mostrati a causa dei limiti di Discord.
}

balance-summary = Il tuo saldo
balance-vp = Punti VALORANT
balance-rp = Punti Radianite
balance-kc = Crediti Kingdom

command-status-name = stato
command-status-description = Mostra lo stato dei servizi VALORANT per una regione
option-status-region-name = regione
option-status-region-description = Regione da controllare (predefinita: quella del tuo account)
status-title = Stato di VALORANT — { $region }
status-all-clear = Non sono stati segnalati incidenti o manutenzioni attive.
status-more = { $count ->
    [one] 1 altra voce non è mostrata.
   *[other] { $count } altre voci non sono mostrate.
}

command-crosshair-name = mirino
command-crosshair-description = Visualizza e copia i tuoi mirini dal gioco
command-crosshair-view-name = mostra
command-crosshair-view-description = Mostra il profilo del mirino, il codice di esportazione e l'anteprima
crosshair-title = Mirino — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = Scegli un profilo del mirino
crosshair-current-profile = Profilo attuale
crosshair-more-profiles = { $count ->
    [one] Un altro profilo non viene mostrato
    *[other] Altri { $count } profili non vengono mostrati
}
crosshair-unavailable = Impossibile caricare le impostazioni del mirino. Riprova più tardi.
crosshair-share-button = Condividi
crosshair-refresh-button = Aggiorna
crosshair-share-preview-description = Questo è esattamente ciò che verrà pubblicato in questo canale.
crosshair-share-post = Pubblica
crosshair-share-cancel = Annulla
crosshair-share-success = Mirino condiviso.
crosshair-share-cancelled = Condivisione annullata.
crosshair-share-guild-only = I mirini possono essere condivisi solo in un canale del server.
crosshair-share-no-permission = BotFragg non può pubblicare immagini in questo canale.
crosshair-share-cooldown = { $seconds ->
    [one] Potrai condividere di nuovo tra { $seconds } secondo.
    *[other] Potrai condividere di nuovo tra { $seconds } secondi.
}
crosshair-share-failed = Impossibile condividere il mirino.

command-profile-name = profilo
command-profile-description = Mostra un profilo VALORANT
profile-unranked = Non classificato
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = Picco { $rank }
profile-level = Livello { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = Partite competitive recenti
profile-no-matches = Nessuna partita recente
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = Competitiva

option-profile-user-name = utente
option-profile-user-description = Utente di cui vuoi visualizzare il profilo
profile-user-not-sharing = Quell utente non condivide il suo profilo.
profile-user-login-expired = Quell'utente deve accedere di nuovo a Riot.
profile-user-not-registered = Quell utente non ha collegato un account Riot.
setting-share-profile = Consentire agli altri di vedere il mio profilo con /profilo
profile-cooldown = { $seconds ->
    [one] Potrai vedere un altro profilo tra { $seconds } secondo.
    *[other] Potrai vedere un altro profilo tra { $seconds } secondi.
}

command-loadout-name = equipaggiamento
command-loadout-description = Mostra le tue skin VALORANT equipaggiate
loadout-group-sidearms = Pistole
loadout-group-smgs-shotguns = Mitra e fucili a pompa
loadout-group-rifles = Fucili
loadout-group-snipers-heavy = Cecchini e armi pesanti
loadout-group-melee = Corpo a corpo
loadout-group-other = Altro
loadout-empty = Nessuna skin a tema equipaggiata
loadout-video-placeholder = Ispeziona una skin equipaggiata
loadout-video-selection-invalid = Questo video non è più disponibile. Usa `/equipaggiamento` per sceglierne un altro.

# top.gg vote
command-vote-name = vota
command-vote-description = Vota BotFragg su top.gg
vote-description = Vota ogni 12 ore per aiutare più giocatori a trovare BotFragg.
vote-not-configured = La votazione non è configurata per questo bot.
join-vote = Vota BotFragg su top.gg per aiutare più giocatori a trovarlo.
moderation-unbanned = Non sei più bloccato dall’utilizzo di BotFragg.
moderation-banned = Sei bloccato dall’utilizzo di BotFragg. Contatta il proprietario del bot se pensi che sia un errore.
