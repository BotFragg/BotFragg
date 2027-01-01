error-command-quota = Un peu trop de commandes à la fois. Réessaie { $timestamp }.
error-command-failed = Je n’ai pas pu terminer ta demande. Réessaie, s’il te plaît.
error-unexpected-failure = { error-command-failed }

    _Mon dev dit que ça marche sur son PC. Il en a de la chance, son PC._
error-bot-starting = Je suis en train de démarrer. Réessaie dans un instant.
error-not-registered = Commence par lier ton compte Riot avec `/connexion`.
error-account-unavailable = Ce compte n’est plus disponible.
error-riot-auth-temporarily-unavailable = L’authentification Riot est temporairement indisponible. Réessaie plus tard.
error-riot-login-expired = Ta session Riot a expiré. Reconnecte-toi avec `/connexion`.
error-riot-services-unavailable = Les services Riot sont actuellement indisponibles. Réessaie plus tard.

    _Riot donne aussi des pénalités AFK à ses propres serveurs ?_

common-direct-message = Message privé
common-next = Suivant
common-no = Non
common-none-listed = Aucun élément dans la liste
common-not-specified = Non précisé
common-page-of = Page { $page } sur { $pages }
common-previous = Précédent
common-type = Type
common-unavailable = Indisponible
common-unknown = Inconnu
common-xp = XP
common-yes = Oui

account-already-selected = **{ $username }** est déjà ton compte actif.
account-no-username = [Sans nom d’utilisateur]
account-not-found = Je n’ai pas trouvé ce compte parmi tes comptes liés.
account-switched = Tu utilises maintenant **{ $number }. { $username }**.
accounts-entry = { $number }. { $username }
accounts-none-left = Tu n’as aucun compte associé.
accounts-page = Page { $page }/{ $pages }
accounts-page-invalid = Cette page n’est pas valide.
accounts-title = Tes comptes associés

component-button-other-owner = Ce bouton appartient à une autre personne. Lance la commande toi-même.
component-button-unavailable = Ce bouton n’est plus disponible.
component-select-other-owner = Ce menu appartient à une autre personne.
component-select-unavailable = Ce menu n’est plus disponible.

command-account-name = compte
command-account-description = Change ton compte VALORANT actif
command-accounts-name = comptes
command-accounts-description = Consulte tes comptes VALORANT associés
command-alert-name = alerte
command-alert-description = Reçois un message privé lorsqu’un skin apparaît dans ta boutique
command-alerts-name = alertes
command-alerts-description = Consulte et gère tes alertes de skins
command-balance-name = solde
command-balance-description = Consulte tes VP, tes Points Radianite et tes crédits Kingdom
command-battlepass-name = passe-de-combat
command-battlepass-description = Consulte ta progression dans le passe de combat
command-botinfo-name = info
command-botinfo-description = Consulte les informations sur BotFragg
command-bundles-name = packs
command-bundles-description = Consulte les packs actuellement à la une dans la boutique
command-deletedata-name = supprimer-donnees
command-deletedata-description = Supprime définitivement tes données BotFragg
command-donate-description = Aide au développement de BotFragg
command-help-name = aide
command-help-description = Consulte les commandes BotFragg disponibles
command-links-name = liens
command-links-description = Consulte les liens officiels de BotFragg
command-login-name = connexion
command-login-description = Associe ton compte Riot
command-logout-name = deconnexion
command-logout-description = Déconnecte ton compte sans supprimer tes alertes ni tes réglages
command-missions-name = missions
command-missions-description = Consulte tes missions quotidiennes et hebdomadaires
command-nightmarket-name = marche-nocturne
command-nightmarket-description = Consulte ton Marché nocturne lorsqu’il est disponible
command-penalties-name = sanctions
command-penalties-description = Consulte tes sanctions de matchmaking
command-ping-name = ping
command-ping-description = Consulte la latence actuelle de BotFragg
command-settings-name = reglages
command-settings-description = Consulte ou modifie tes réglages
command-settings-set-name = modifier
command-settings-set-description = Modifie un réglage
command-settings-view-name = consulter
command-settings-view-description = Consulte tes réglages actuels
command-shop-name = boutique
command-shop-description = Consulte ta boutique quotidienne
command-testalerts-name = tester-alertes
command-testalerts-description = Vérifie que les messages privés d’alerte peuvent être envoyés

option-account-account-name = compte
option-alert-account-name = compte
option-alert-account-description = Choisis un compte ou tous tes comptes. Laisse ce champ vide pour utiliser tes réglages.
option-account-account-description = Compte VALORANT associé vers lequel basculer
option-alert-skin-name = skin
option-alert-skin-description = Skin pour lequel tu souhaites recevoir une alerte
option-logout-account-name = compte
option-logout-account-description = Compte VALORANT associé à déconnecter
option-deletedata-confirm-name = confirmer
option-deletedata-confirm-description = Confirme la suppression définitive de tes données
option-settings-set-setting-name = reglage
option-settings-set-setting-description = Réglage à modifier
option-shop-user-name = utilisateur
option-shop-user-description = Utilisateur dont tu souhaites consulter la boutique partagée

ping-title = 🏓 Pong
ping-websocket-latency = Latence WebSocket
ping-database-latency = Latence de la base de données

botinfo-title = À propos de { $name }
botinfo-description = BotFragg est un compagnon VALORANT qui te permet de consulter ta boutique, ton solde, ta progression dans le passe de combat et tes alertes.
botinfo-recent-commits = Commits récents
botinfo-commits-unavailable = L’historique des commits est actuellement indisponible.
botinfo-no-commits = Aucun commit trouvé.
botinfo-commit = Commit
botinfo-commit-date = { $timestamp }
botinfo-community = Communauté
botinfo-servers = **Serveurs :** { $count }
botinfo-registered-users = **Utilisateurs inscrits :** { $count }
botinfo-members = **Membres :** { $count }
botinfo-channels = **Salons :** { $count }
botinfo-commands = **Commandes :** { $count }
botinfo-software = Logiciel
botinfo-source-lines = **Lignes de code :** { $count }
botinfo-python = **Python :** { $version }
botinfo-discord-py = **discord.py :** { $version }
botinfo-process = Processus
botinfo-os = **Système d’exploitation :** { $name }
botinfo-bot-uptime = **Temps de fonctionnement du bot :** { $timestamp }
botinfo-system-uptime = **Temps de fonctionnement du système :** { $timestamp }
botinfo-process-cpu = **Processeur du processus :** { $value }{ $unit }
botinfo-memory = **Mémoire :** { $value }{ $unit }

help-title = Aide de BotFragg
help-intro = Toutes les commandes sont disponibles sous forme de commandes slash (`/`).
help-command-entry = { $command } — { $description }
help-category-commands = Commandes { $category }
help-category-misc = Divers
help-category-valorant = VALORANT
links-title = 🔗 Liens
links-description = Utilise les boutons ci-dessous pour accéder aux ressources de BotFragg.
donate-title = 💜 Soutenir BotFragg
donate-description = BotFragg est gratuit et open source. Si tu veux soutenir son développement, choisis l’une des options ci-dessous.

link-invite = Inviter BotFragg
link-support = Serveur d’assistance
link-vote = Voter pour BotFragg
link-website = Site web
link-github = Dépôt GitHub

staff-owner-only = Cette commande est réservée au propriétaire du bot.

dev-maintenance-title = Maintenance en cours
dev-maintenance-description = Je suis en maintenance. Réessaie dans un instant.
dev-maintenance-reason = Motif
dev-announcement-title = Des nouvelles de BotFragg
dev-announcement-read-button = Marquer comme lu
dev-announcement-read = C’est fait, j’ai marqué ce message comme lu.

alert-already-exists = Tu as déjà une alerte pour **{ $skin }**.
alert-created = Je te préviendrai dès que **{ $skin }** sera disponible.
alert-control-invalid = Ce contrôle d’alerte n’est pas valide.
alert-no-longer-exists = Cette alerte n’existe plus.
alert-page-invalid = Cette page d’alertes n’est pas valide.
alert-removed = J’ai supprimé l’alerte pour **{ $skin }** sur le compte ci-dessous.
alert-that-skin = ce skin
alert-unknown-skin = Skin inconnu
alert-skin-not-found = Je n’ai pas trouvé ce skin. Essaie de le choisir dans les suggestions.
alert-skin-no-longer-in-catalog = Ce skin n’est plus disponible.
alert-test-message = Alerte de test · **{ $username }** · **{ $skin }**
    La boutique se renouvelle { $timestamp }
alerts-empty = Tu n’as aucune alerte active.
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = Tous les comptes
setting-alert-all-accounts = Créer mes alertes pour tous mes comptes liés par défaut
settings-toggle-placeholder = Quel réglage veux-tu modifier ?
daily-shop-disable-button = Désactiver les MP quotidiens de la boutique
daily-shop-disabled = Je ne t’enverrai plus ta boutique chaque jour. Tes alertes de skins restent inchangées.
alerts-title = Tes alertes
alerts-remove-button = Supprimer l’alerte
alerts-credentials-expired = La connexion à Riot a expiré pour les comptes ci-dessous. Reconnecte-toi à chacun pour que je puisse consulter sa boutique et t’envoyer tes alertes.
test-alerts-dm-failed = Je n’ai pas pu t’envoyer de MP. Vérifie tes paramètres de confidentialité Discord et réessaie.
test-alerts-sent = Je t’ai envoyé un message privé de test. Regarde tes MP !
test-alerts-generic-message = Alerte de test reçue ! Je vise mieux en MP, on dirait.

alert-notification = **{ $skin }** est dans la boutique quotidienne de **{ $username }** ! La boutique se renouvelle { $timestamp }.

alert-notification-night-market = **{ $skin }** est au Marché nocturne de **{ $username }** ! L’offre se termine { $timestamp }.

login-modal-title = Terminer la connexion à Riot
login-modal-label = URL de connexion
login-modal-placeholder = Colle l’URL de ton navigateur
login-instructions-title = Se connecter à Riot
login-instructions = Associe ton compte Riot pour consulter ta boutique, ton solde, ta progression dans le passe de combat et tes alertes.
login-instructions-step-1 = **1.** Sélectionne **Se connecter à Riot**, puis connecte-toi sur le site de Riot.
login-instructions-step-2 = **2.** Après la connexion, une page blanche ou une erreur peut s’afficher. C’est normal. Laisse l’onglet ouvert.
login-instructions-step-3 = **3.** Copie l’URL complète dans la barre d’adresse de ton navigateur.
login-instructions-step-4 = **4.** Sélectionne **Coller l’URL** et colle l’URL copiée pour terminer la connexion.
login-security-notice = Colle uniquement l’URL. Ne partage jamais ton mot de passe ni tes codes de vérification.
login-source-notice = Tu peux consulter le [code de BotFragg](https://github.com/BotFragg/BotFragg) et lire [comment tes données sont traitées](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md). Si le projet te plaît, tu peux lui donner une étoile sur GitHub.
login-button = Se connecter à Riot
login-paste-button = Coller l’URL
login-open-shop-button = Ouvrir ma boutique
login-account-limit = Tu peux associer jusqu’à { $max_accounts } comptes.
login-account-already-linked = Ce compte Riot est déjà associé à un autre utilisateur Discord.
login-code-missing = Je n’ai pas trouvé le code de connexion. Copie l’URL complète depuis la barre d’adresse et réessaie.
login-attempt-expired = Cette tentative de connexion a expiré. Lance `/connexion` pour réessayer.
login-code-rejected = Riot a refusé le code de connexion. Il a peut-être expiré ou a déjà été utilisé.
login-nonce-mismatch = La réponse de connexion ne correspond pas à cette tentative.
login-token-no-account = Riot n’a pas renvoyé d’identifiant de compte.
login-account-details-unavailable = Les informations du compte Riot sont actuellement indisponibles.
login-account-details-missing = Impossible de charger les informations du compte Riot.
login-failed = Je n’ai pas pu te connecter. Réessaie avec `/connexion`.
login-success = Tu utilises maintenant le compte **{ $username }**.

logout-account-not-found = Je n’ai pas trouvé ce compte parmi tes comptes liés.
logout-success = Le compte **{ $username }** a été déconnecté. Tes alertes et tes réglages ont été conservés.
deletedata-confirm-required = Définis **confirmer** sur **Oui** pour supprimer définitivement tes données.
deletedata-no-data = Aucune donnée BotFragg à supprimer. Les journaux opérationnels des commandes sont conservés jusqu’à { $days } jours. Les dossiers de modération, s’il y en a, sont conservés jusqu’à ce qu’un opérateur les supprime.
deletedata-success = Les données de ton compte ont été définitivement supprimées. Les journaux opérationnels des commandes sont conservés jusqu’à { $days } jours. Les dossiers de modération, s’il y en a, sont conservés jusqu’à ce qu’un opérateur les supprime.

battlepass-summary = **{ $act }** se termine le { $timestamp }
battlepass-current-act = Acte actuel
battlepass-current-tier = Niveau actuel
battlepass-next-reward = Prochaine récompense
battlepass-completed = Passe de combat terminé ! Tu viens de débloquer une pause bien méritée.
battlepass-unknown-reward = Récompense inconnue
battlepass-radianite = Radianite
battlepass-reward-type-skin = Skin d’arme
battlepass-reward-type-buddy = Porte-bonheur d’arme
battlepass-reward-type-player-card = Carte de joueur
battlepass-reward-type-spray = Graffiti
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = Monnaie
battlepass-reward-type-finished = Terminé
battlepass-reward-type-unknown = Inconnu
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = Tes missions
missions-empty = Tu n’as aucune mission active.
missions-group-expires = { $kind } · Expire le { $timestamp }
mission-group-daily = Missions quotidiennes
mission-group-weekly = Missions hebdomadaires
mission-group-other = Missions
missions-details-unavailable = Détails des missions indisponibles
mission-default = Mission
missions-xp = { $xp } XP
missions-xp-unavailable = XP indisponible
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = Progression indisponible

penalties-title = Sanctions de matchmaking
penalties-empty = Aucune sanction n’a été trouvée pour **{ $player }**.
penalties-account = Compte : **{ $player }**
penalties-expires = **Expire le :** { $expiry }
penalties-games-remaining = **Parties restantes :** { $games }
penalties-platform-scope = **S’applique à :** { $scope }
penalties-all-platforms = Toutes les plateformes
penalties-effects = **Effets :** { $effects }
penalties-warning = **Avertissement :** { $warning }
penalties-warning-tier = Niveau { $tier }
penalties-unknown-infraction = Infraction inconnue
penalties-page-invalid = Cette page de sanctions n’est pas valide.
penalties-effect-delayed-penalty = Sanction différée
penalties-effect-game-ban = Bannissement du jeu
penalties-effect-queue-delay = Délai de file d’attente
penalties-effect-queue-restriction = Restriction de file d’attente
penalties-effect-ranked-rating-penalty = Pénalité de classement
penalties-effect-riot-restriction = Restriction Riot
penalties-effect-riot-notification = Notification Riot
penalties-effect-xp-multiplier = Multiplicateur d’XP
penalties-effect-premier-restriction = Restriction Premier
penalties-effect-warning = Avertissement

settings-view-title = Tes réglages
settings-view-description = Choisis un réglage ci-dessous pour l’activer ou le désactiver.
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    Choisis Oui pour activer cette option ou Non pour la désactiver.
settings-updated = C’est enregistré ! **{ $setting }** → **{ $value }**
settings-unknown-setting = Réglage inconnu.
setting-daily-shop = M’envoyer la boutique du jour en MP
setting-hide-ign = Masquer mon nom en jeu
setting-night-market-alerts = Me prévenir quand un skin de ma liste apparaît au Marché nocturne
setting-share-shop = Autoriser les autres à voir ma boutique avec /boutique

shop-user-not-sharing = Cet utilisateur n’est pas inscrit ou n’a pas partagé sa boutique.
shop-daily-header = Boutique du jour de **{ $username }** · Renouvellement { $timestamp }
shop-night-market-header = Marché nocturne de **{ $username }** · Fin { $timestamp }
shop-night-market-summary = Économies totales : { $currency } **{ $total }** · Meilleure réduction : **{ $percent }%**
shop-accessory-header = Boutique d’accessoires de **{ $username }** · Renouvellement { $timestamp }
shop-night-market-button = Marché nocturne
shop-featured-bundles-button = Packs à la une
shop-accessory-button = Boutique d’accessoires
shop-skin-button = Boutique de skins
shop-account-select-placeholder = Changer de compte
shop-skin-select-placeholder = Sélectionne un skin pour voir ses vidéos
shop-available-until = L’offre se termine { $timestamp }
shop-price-unavailable = Prix indisponible
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = Pack à la une
shop-control-invalid = Ce contrôle n’est pas valide.
shop-bundle-selection-invalid = Ce pack n’est plus disponible. Relance `/packs`.
shop-featured-bundle-unavailable = Ce pack n’est plus disponible.
shop-skin-selection-invalid = Ce skin n’est plus disponible. Relance `/boutique`.
shop-skin-unavailable = Ce skin n’est plus disponible. Relance `/boutique`.
shop-video-selection-invalid = Cette vidéo n’est plus disponible. Relance `/boutique`.
skin-video-unavailable = Cette vidéo n’est plus disponible.
skin-no-variants = Aucune vidéo de niveau ou de variante n’est disponible pour ce skin.
skin-variant-select-placeholder = Sélectionne un niveau ou une variante
skin-variant-prompt = Sélectionne une vidéo de niveau ou de variante pour { $skin }.
shop-account-selection-invalid = Cette sélection de compte n’est pas valide.
shop-night-market-none = **Aucun Marché nocturne n’est actuellement disponible.**
shop-accessory-all-owned = Aucun accessoire n’est disponible pour le moment.
skin-level = Niveau
skin-chroma = Variante

bundles-currently-featured = Packs actuellement à la une dans la boutique.
bundles-title = Packs à la une
bundles-none-featured = Aucun pack n’est actuellement à la une.
bundles-select-placeholder = Sélectionne un pack
bundles-price = Prix du pack : { $price }
bundles-omitted = { $count ->
    [one] 1 pack supplémentaire n’est pas affiché.
   *[other] { $count } packs supplémentaires ne sont pas affichés.
}
bundles-unmatched-items = { $count ->
    [one] 1 élément du pack n’a pas pu être identifié.
   *[other] { $count } éléments du pack n’ont pas pu être identifiés.
}
bundles-hidden-items = { $count ->
    [one] 1 élément supplémentaire du pack n’est pas affiché en raison des limites de Discord.
   *[other] { $count } éléments supplémentaires du pack ne sont pas affichés en raison des limites de Discord.
}

balance-summary = Ton solde
balance-vp = Points VALORANT
balance-rp = Points Radianite
balance-kc = Crédits Kingdom

command-status-name = statut
command-status-description = Affiche l'état des services VALORANT pour une région
option-status-region-name = région
option-status-region-description = Région à vérifier (celle de ton compte par défaut)
status-title = Statut VALORANT — { $region }
status-all-clear = Aucun incident ni maintenance actif n'a été signalé.
status-more = { $count ->
    [one] 1 autre entrée n'est pas affichée.
   *[other] { $count } autres entrées ne sont pas affichées.
}

command-crosshair-name = reticule
command-crosshair-description = Affiche et copie tes réticules de jeu
command-crosshair-view-name = voir
command-crosshair-view-description = Affiche le profil de réticule, le code d'export et un aperçu
crosshair-title = Réticule — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = Choisis un profil de réticule
crosshair-current-profile = Profil actuel
crosshair-more-profiles = { $count ->
    [one] Un autre profil n’est pas affiché
    *[other] { $count } autres profils ne sont pas affichés
}
crosshair-unavailable = Je n’ai pas pu charger tes réglages de réticule. Réessaie plus tard.
crosshair-share-button = Partager
crosshair-refresh-button = Actualiser
crosshair-share-preview-description = C'est exactement ce qui sera publié dans ce salon.
crosshair-share-post = Publier
crosshair-share-cancel = Annuler
crosshair-share-success = Réticule partagé.
crosshair-share-cancelled = Partage annulé.
crosshair-share-guild-only = Les réticules ne peuvent être partagés que dans un salon de serveur.
crosshair-share-no-permission = BotFragg ne peut pas publier d'images dans ce salon.
crosshair-share-cooldown = { $seconds ->
    [one] Tu pourras partager à nouveau dans { $seconds } seconde.
    *[other] Tu pourras partager à nouveau dans { $seconds } secondes.
}
crosshair-share-failed = Le réticule n'a pas pu être partagé.

command-profile-name = profil
command-profile-description = Affiche un profil VALORANT
profile-unranked = Non classé
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = Record { $rank }
profile-level = Niveau { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = Dernières parties compétitives
profile-no-matches = Aucune partie récente
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = Compétitif

option-profile-user-name = utilisateur
option-profile-user-description = Utilisateur dont tu souhaites consulter le profil
profile-user-not-sharing = Cet utilisateur ne partage pas son profil.
profile-user-login-expired = Cet utilisateur doit se reconnecter à Riot.
profile-user-not-registered = Cet utilisateur n a pas lié de compte Riot.
setting-share-profile = Autoriser les autres à voir mon profil avec /profil
profile-cooldown = { $seconds ->
    [one] Tu pourras consulter un autre profil dans { $seconds } seconde.
    *[other] Tu pourras consulter un autre profil dans { $seconds } secondes.
}

command-loadout-name = équipement
command-loadout-description = Affiche tes skins VALORANT équipés
loadout-group-sidearms = Pistolets
loadout-group-smgs-shotguns = PM et fusils à pompe
loadout-group-rifles = Fusils d'assaut
loadout-group-snipers-heavy = Snipers et armes lourdes
loadout-group-melee = Corps à corps
loadout-group-other = Autres
loadout-empty = Aucun skin thématique équipé
loadout-video-placeholder = Inspecter un skin équipé
loadout-video-selection-invalid = Cette vidéo n’est plus disponible. Relance `/équipement` pour en choisir une autre.

# top.gg vote
command-vote-name = vote
command-vote-description = Vote pour BotFragg sur top.gg
vote-description = Tu peux voter toutes les 12 heures pour faire découvrir BotFragg à d’autres joueurs.
vote-not-configured = Le vote n'est pas configuré pour ce bot.
join-vote = Votez pour BotFragg sur top.gg pour aider plus de joueurs à le trouver.
moderation-unbanned = Tu n’es plus banni de BotFragg.
moderation-banned = Tu es banni de BotFragg. Contacte le propriétaire du bot si tu penses qu’il s’agit d’une erreur.
