error-command-quota = Has usado demasiados comandos seguidos. Inténtalo de nuevo { $timestamp }.
error-command-failed = No pude completar tu solicitud. Vuelve a intentarlo.
error-unexpected-failure = { error-command-failed }

    _Mi dev dice que en su PC sí funciona. Qué suerte tiene su PC._
error-bot-starting = Todavía estoy arrancando. Inténtalo de nuevo en un momento.
error-not-registered = Primero vincula tu cuenta de Riot con `/iniciar-sesion`.
error-account-unavailable = Esta cuenta ya no está disponible.
error-riot-auth-temporarily-unavailable = La autenticación de Riot no está disponible temporalmente. Inténtalo de nuevo más tarde.
error-riot-login-expired = Tu sesión de Riot caducó. Vuelve a iniciar sesión con `/iniciar-sesion`.
error-riot-services-unavailable = Los servicios de Riot no están disponibles en este momento. Inténtalo de nuevo más tarde.

    _¿Riot también sanciona a sus servidores por quedarse AFK?_

common-direct-message = Mensaje directo
common-next = Siguiente
common-no = No
common-none-listed = No hay elementos en la lista
common-not-specified = No especificado
common-page-of = Página { $page } de { $pages }
common-previous = Anterior
common-type = Tipo
common-unavailable = No disponible
common-unknown = Desconocido
common-xp = XP
common-yes = Sí

account-already-selected = **{ $username }** ya es tu cuenta activa.
account-no-username = [Sin nombre de usuario]
account-not-found = No encontré esa cuenta entre tus cuentas vinculadas.
account-switched = Ahora estás usando **{ $number }. { $username }**.
accounts-entry = { $number }. { $username }
accounts-none-left = No tienes cuentas vinculadas.
accounts-page = Página { $page }/{ $pages }
accounts-page-invalid = Esta página no es válida.
accounts-title = Tus cuentas vinculadas

component-button-other-owner = Este botón pertenece a otro usuario. Ejecuta el comando tú mismo.
component-button-unavailable = Este botón ya no está disponible.
component-select-other-owner = Este menú pertenece a otro usuario.
component-select-unavailable = Este menú ya no está disponible.

command-account-name = cuenta
command-account-description = Cambia tu cuenta activa de VALORANT
command-accounts-name = cuentas
command-accounts-description = Consulta tus cuentas de VALORANT vinculadas
command-alert-name = alerta
command-alert-description = Recibe un mensaje directo cuando aparezca una skin en tu tienda
command-alerts-name = alertas
command-alerts-description = Consulta y gestiona tus alertas de skins
command-balance-name = saldo
command-balance-description = Consulta tu saldo de VP, Radianita y Créditos de Kingdom
command-battlepass-name = pase-de-batalla
command-battlepass-description = Consulta tu progreso en el pase de batalla
command-botinfo-name = info
command-botinfo-description = Consulta información sobre BotFragg
command-bundles-name = paquetes
command-bundles-description = Consulta los paquetes destacados en la tienda
command-deletedata-name = eliminar-datos
command-deletedata-description = Elimina permanentemente tus datos de BotFragg
command-donate-description = Apoya el desarrollo de BotFragg
command-help-name = ayuda
command-help-description = Consulta los comandos disponibles de BotFragg
command-links-name = enlaces
command-links-description = Consulta los enlaces oficiales de BotFragg
command-login-name = iniciar-sesion
command-login-description = Vincula tu cuenta de Riot
command-logout-name = cerrar-sesion
command-logout-description = Cierra la sesión de tu cuenta sin borrar tus alertas ni tu configuración
command-missions-name = misiones
command-missions-description = Consulta tus misiones diarias y semanales
command-nightmarket-name = mercado-nocturno
command-nightmarket-description = Consulta tu Mercado nocturno cuando esté disponible
command-penalties-name = penalizaciones
command-penalties-description = Consulta tus penalizaciones de emparejamiento
command-ping-name = ping
command-ping-description = Consulta la latencia actual de BotFragg
command-settings-name = configuracion
command-settings-description = Consulta o cambia tu configuración
command-settings-set-name = cambiar
command-settings-set-description = Cambia una opción de configuración
command-settings-view-name = ver
command-settings-view-description = Consulta tu configuración actual
command-shop-name = tienda
command-shop-description = Consulta tu tienda diaria
command-testalerts-name = probar-alertas
command-testalerts-description = Comprueba si se pueden enviar alertas por mensaje directo

option-account-account-name = cuenta
option-alert-account-name = cuenta
option-alert-account-description = Elige una cuenta o todas. Déjalo en blanco para usar tu configuración.
option-account-account-description = Cuenta de VALORANT vinculada a la que quieres cambiar
option-alert-skin-name = skin
option-alert-skin-description = Skin para la que quieres recibir una alerta
option-logout-account-name = cuenta
option-logout-account-description = Cuenta de VALORANT vinculada de la que quieres cerrar sesión
option-deletedata-confirm-name = confirmar
option-deletedata-confirm-description = Confirma que quieres borrar tus datos permanentemente
option-settings-set-setting-name = configuracion
option-settings-set-setting-description = Opción de configuración que quieres cambiar
option-shop-user-name = usuario
option-shop-user-description = Usuario cuya tienda compartida quieres consultar

ping-title = 🏓 Pong
ping-websocket-latency = Latencia del WebSocket
ping-database-latency = Latencia de la base de datos

botinfo-title = Acerca de { $name }
botinfo-description = BotFragg es un bot de VALORANT para consultar tu tienda, saldo, progreso en el pase de batalla y alertas.
botinfo-recent-commits = Commits recientes
botinfo-commits-unavailable = El historial de commits no está disponible en este momento.
botinfo-no-commits = No se encontraron commits.
botinfo-commit = Commit
botinfo-commit-date = { $timestamp }
botinfo-community = Comunidad
botinfo-servers = **Servidores:** { $count }
botinfo-registered-users = **Usuarios registrados:** { $count }
botinfo-members = **Miembros:** { $count }
botinfo-channels = **Canales:** { $count }
botinfo-commands = **Comandos:** { $count }
botinfo-software = Software
botinfo-source-lines = **Líneas de código:** { $count }
botinfo-python = **Python:** { $version }
botinfo-discord-py = **discord.py:** { $version }
botinfo-process = Proceso
botinfo-os = **Sistema operativo:** { $name }
botinfo-bot-uptime = **Tiempo activo del bot:** { $timestamp }
botinfo-system-uptime = **Tiempo activo del sistema:** { $timestamp }
botinfo-process-cpu = **CPU del proceso:** { $value }{ $unit }
botinfo-memory = **Memoria:** { $value }{ $unit }

help-title = Ayuda de BotFragg
help-intro = Todos los comandos están disponibles como comandos slash (`/`).
help-command-entry = { $command } — { $description }
help-category-commands = Comandos: { $category }
help-category-misc = Varios
help-category-valorant = VALORANT
links-title = 🔗 Enlaces
links-description = Usa los botones de abajo para acceder a los recursos de BotFragg.
donate-title = 💜 Apoya a BotFragg
donate-description = BotFragg es gratis y de código abierto. Si quieres apoyar el proyecto, elige una de las opciones de abajo.

link-invite = Invitar a BotFragg
link-support = Servidor de soporte
link-vote = Votar por BotFragg
link-website = Sitio web
link-github = Repositorio de GitHub

staff-owner-only = Este comando está restringido al propietario del bot.

dev-maintenance-title = Estamos en mantenimiento
dev-maintenance-description = BotFragg está en mantenimiento. Vuelve a intentarlo en un rato.
dev-maintenance-reason = Motivo
dev-announcement-title = Novedades de BotFragg
dev-announcement-read-button = Marcar como leído
dev-announcement-read = ¡Listo! Marqué el mensaje como leído.

alert-already-exists = Ya tienes una alerta para **{ $skin }**.
alert-created = Te avisaré cuando aparezca **{ $skin }**.
alert-control-invalid = Este control de alerta no es válido.
alert-no-longer-exists = Esta alerta ya no existe.
alert-page-invalid = Esta página de alertas no es válida.
alert-removed = Quité la alerta de **{ $skin }** de la cuenta que aparece abajo.
alert-that-skin = esta skin
alert-unknown-skin = Skin desconocida
alert-skin-not-found = No encontré esa skin. Prueba a elegir una de las sugerencias.
alert-skin-no-longer-in-catalog = Esta skin ya no está disponible.
alert-test-message = Alerta de prueba · **{ $username }** · **{ $skin }**
    La tienda se renueva { $timestamp }
alerts-empty = No tienes alertas activas.
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = Todas las cuentas
setting-alert-all-accounts = Crear las alertas nuevas para todas mis cuentas vinculadas por defecto
settings-toggle-placeholder = ¿Qué opción quieres cambiar?
daily-shop-disable-button = Desactivar mensajes diarios de la tienda
daily-shop-disabled = Ya no te enviaré la tienda diaria por mensaje privado. Tus alertas de skins siguen igual.
alerts-title = Tus alertas
alerts-remove-button = Eliminar alerta
alerts-credentials-expired = La sesión de Riot caducó en las cuentas de abajo. Vuelve a iniciar sesión en cada una para que pueda revisar la tienda y enviarte alertas.
test-alerts-dm-failed = No pude enviarte un mensaje privado. Revisa los ajustes de privacidad de Discord y vuelve a intentarlo.
test-alerts-sent = Te envié un mensaje de prueba. ¡Revisa tus mensajes privados!
test-alerts-generic-message = ¡Llegó la alerta de prueba! Parece que tengo mejor puntería por DM.

alert-notification = ¡**{ $skin }** está en la tienda diaria de **{ $username }**! La tienda se renueva { $timestamp }.

alert-notification-night-market = ¡**{ $skin }** está en el Mercado nocturno de **{ $username }**! La oferta termina { $timestamp }.

login-modal-title = Completa el inicio de sesión de Riot
login-modal-label = URL de inicio de sesión
login-modal-placeholder = Pega la URL de tu navegador
login-instructions-title = Inicia sesión en Riot
login-instructions = Vincula tu cuenta de Riot para consultar tu tienda, saldo, progreso en el pase de batalla y alertas.
login-instructions-step-1 = **1.** Selecciona **Iniciar sesión en Riot** y accede al sitio web de Riot.
login-instructions-step-2 = **2.** Después de iniciar sesión, puede aparecer una página en blanco o un error. Es normal. Mantén abierta la pestaña.
login-instructions-step-3 = **3.** Copia la URL completa de la barra de direcciones del navegador.
login-instructions-step-4 = **4.** Selecciona **Pegar URL** y pega la URL copiada para completar la vinculación.
login-security-notice = Pega únicamente la URL. No compartas nunca tu contraseña ni tus códigos de verificación.
login-source-notice = BotFragg es de código abierto: [BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) - consulta [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md) para saber cómo se tratan tus datos. Si BotFragg te resulta útil, considera darle una estrella al repositorio.
login-button = Iniciar sesión en Riot
login-paste-button = Pegar URL
login-open-shop-button = Abrir mi tienda
login-account-limit = Puedes vincular hasta { $max_accounts } cuentas.
login-account-already-linked = Esta cuenta de Riot ya está vinculada a otro usuario de Discord.
login-code-missing = No encontré el código de inicio de sesión. Copia la URL completa de la barra de direcciones y vuelve a intentarlo.
login-attempt-expired = Este intento de inicio de sesión expiró. Ejecuta `/iniciar-sesion` para intentarlo de nuevo.
login-code-rejected = Riot rechazó el código de inicio de sesión. Pudo haber expirado o ya haberse usado.
login-nonce-mismatch = La respuesta de inicio de sesión no coincide con este intento.
login-token-no-account = Riot no ha devuelto un identificador de cuenta.
login-account-details-unavailable = Los datos de la cuenta de Riot no están disponibles en este momento.
login-account-details-missing = No se pudieron cargar los datos de la cuenta de Riot.
login-failed = No pude iniciar tu sesión. Vuelve a intentarlo con `/iniciar-sesion`.
login-success = Iniciaste sesión como **{ $username }**.

logout-account-not-found = No encontré esa cuenta entre tus cuentas vinculadas.
logout-success = Cerraste sesión de **{ $username }**. Tus alertas y configuración se conservaron.
deletedata-confirm-required = Establece **confirmar** en **Sí** para eliminar tus datos permanentemente.
deletedata-no-data = No hay datos de BotFragg que eliminar. Los registros operativos de comandos se conservan hasta { $days } días. Los registros de moderación, si los hay, se conservan hasta que un operador los elimine.
deletedata-success = Los datos de tu cuenta se eliminaron permanentemente. Los registros operativos de comandos se conservan hasta { $days } días. Los registros de moderación, si los hay, se conservan hasta que un operador los elimine.

battlepass-summary = **{ $act }** termina { $timestamp }
battlepass-current-act = Acto actual
battlepass-current-tier = Nivel actual
battlepass-next-reward = Siguiente recompensa
battlepass-completed = ¡Completaste el pase de batalla! Desbloqueaste un descanso bien merecido.
battlepass-unknown-reward = Recompensa desconocida
battlepass-radianite = Radianita
battlepass-reward-type-skin = Skin de arma
battlepass-reward-type-buddy = Compañero de armas
battlepass-reward-type-player-card = Tarjeta de jugador
battlepass-reward-type-spray = Grafiti
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = Moneda
battlepass-reward-type-finished = Completado
battlepass-reward-type-unknown = Desconocido
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = Tus misiones
missions-empty = No tienes misiones activas.
missions-group-expires = { $kind } · Expira { $timestamp }
mission-group-daily = Misiones diarias
mission-group-weekly = Misiones semanales
mission-group-other = Misiones
missions-details-unavailable = Los detalles de las misiones no están disponibles.
mission-default = Misión
missions-xp = { $xp } XP
missions-xp-unavailable = XP no disponible
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = Progreso no disponible.

penalties-title = Penalizaciones de emparejamiento
penalties-empty = No se encontraron penalizaciones para **{ $player }**.
penalties-account = Cuenta: **{ $player }**
penalties-expires = **Expira:** { $expiry }
penalties-games-remaining = **Partidas restantes:** { $games }
penalties-platform-scope = **Se aplica a:** { $scope }
penalties-all-platforms = Todas las plataformas
penalties-effects = **Efectos:** { $effects }
penalties-warning = **Advertencia:** { $warning }
penalties-warning-tier = Nivel { $tier }
penalties-unknown-infraction = Infracción desconocida
penalties-page-invalid = Esta página de penalizaciones no es válida.
penalties-effect-delayed-penalty = Penalización aplazada
penalties-effect-game-ban = Suspensión del juego
penalties-effect-queue-delay = Retraso en la cola
penalties-effect-queue-restriction = Restricción de cola
penalties-effect-ranked-rating-penalty = Penalización de puntos de clasificación
penalties-effect-riot-restriction = Restricción de Riot
penalties-effect-riot-notification = Notificación de Riot
penalties-effect-xp-multiplier = Multiplicador de XP
penalties-effect-premier-restriction = Restricción de Premier
penalties-effect-warning = Advertencia

settings-view-title = Tu configuración
settings-view-description = Elige una opción para activarla o desactivarla.
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    Elige Sí para activar esta opción o No para desactivarla.
settings-updated = ¡Listo! **{ $setting }** → **{ $value }**
settings-unknown-setting = Configuración desconocida.
setting-daily-shop = Recibir mi tienda diaria por mensaje privado
setting-hide-ign = Ocultar mi nombre en el juego
setting-night-market-alerts = Avisarme si una skin que busco aparece en el Mercado nocturno
setting-share-shop = Permitir que otros vean mi tienda con /tienda

shop-user-not-sharing = Este usuario no está registrado o no ha compartido su tienda.
shop-daily-header = Tienda diaria de **{ $username }** (se actualiza { $timestamp })
shop-night-market-header = Mercado nocturno de **{ $username }** (termina { $timestamp })
shop-night-market-summary = Ahorro total: { $currency } **{ $total }** · Mejor descuento: **{ $percent }%**
shop-accessory-header = Tienda de accesorios de **{ $username }** (se actualiza { $timestamp })
shop-night-market-button = Mercado nocturno
shop-featured-bundles-button = Paquetes destacados
shop-accessory-button = Tienda de accesorios
shop-skin-button = Tienda de skins
shop-account-select-placeholder = Cambiar de cuenta
shop-skin-select-placeholder = Selecciona una skin para ver sus videos
shop-available-until = La oferta termina { $timestamp }
shop-price-unavailable = Precio no disponible
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = Paquete destacado
shop-control-invalid = Este control no es válido.
shop-bundle-selection-invalid = Este paquete ya no está disponible. Ejecuta `/paquetes` de nuevo.
shop-featured-bundle-unavailable = Este paquete ya no está disponible.
shop-skin-selection-invalid = Esta skin ya no está disponible. Ejecuta `/tienda` de nuevo.
shop-skin-unavailable = Esta skin ya no está disponible. Ejecuta `/tienda` de nuevo.
shop-video-selection-invalid = Este video ya no está disponible. Ejecuta `/tienda` de nuevo.
skin-video-unavailable = Este video ya no está disponible.
skin-no-variants = No hay videos de niveles o variantes disponibles para esta skin.
skin-variant-select-placeholder = Selecciona un nivel o una variante
skin-variant-prompt = Selecciona un video de nivel o variante para { $skin }.
shop-account-selection-invalid = Esta selección de cuenta no es válida.
shop-night-market-none = **El Mercado nocturno no está disponible en este momento.**
shop-accessory-all-owned = No hay accesorios disponibles en este momento.
skin-level = Nivel
skin-chroma = Variante

bundles-currently-featured = Paquetes destacados actualmente en la tienda.
bundles-title = Paquetes destacados
bundles-none-featured = No hay paquetes destacados en este momento.
bundles-select-placeholder = Selecciona un paquete
bundles-price = Precio del paquete: { $price }
bundles-omitted = { $count ->
    [one] No se muestra 1 paquete adicional.
   *[other] No se muestran { $count } paquetes adicionales.
}
bundles-unmatched-items = { $count ->
    [one] No se pudo identificar 1 elemento del paquete.
   *[other] No se pudieron identificar { $count } elementos del paquete.
}
bundles-hidden-items = { $count ->
    [one] No se muestra 1 elemento adicional del paquete debido a los límites de tamaño de Discord.
   *[other] No se muestran { $count } elementos adicionales del paquete debido a los límites de tamaño de Discord.
}

balance-summary = Tu saldo
balance-vp = Puntos de VALORANT
balance-rp = Puntos de Radianita
balance-kc = Créditos de Kingdom

command-status-name = estado
command-status-description = Muestra el estado de los servicios de VALORANT en una región
option-status-region-name = región
option-status-region-description = Región que se va a consultar (por defecto, la de tu cuenta)
status-title = Estado de VALORANT — { $region }
status-all-clear = No se han notificado incidentes ni mantenimientos activos.
status-more = { $count ->
    [one] No se muestra 1 entrada más.
   *[other] No se muestran { $count } entradas más.
}

command-crosshair-name = mira
command-crosshair-description = Ve y copia tus miras del juego
command-crosshair-view-name = ver
command-crosshair-view-description = Muestra el perfil de mira, el código de exportación y una vista previa
crosshair-title = Mira — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = Elige un perfil de mira
crosshair-current-profile = Perfil actual
crosshair-more-profiles = { $count ->
    [one] No se muestra 1 perfil más
    *[other] No se muestran { $count } perfiles más
}
crosshair-unavailable = No se pudo cargar la configuración de la mira. Inténtalo más tarde.
crosshair-share-button = Compartir
crosshair-refresh-button = Actualizar
crosshair-share-preview-description = Esto es exactamente lo que se publicará en este canal.
crosshair-share-post = Publicar
crosshair-share-cancel = Cancelar
crosshair-share-success = Mira compartida.
crosshair-share-cancelled = Compartir cancelado.
crosshair-share-guild-only = Las miras solo se pueden compartir en un canal de servidor.
crosshair-share-no-permission = BotFragg no puede publicar imágenes en este canal.
crosshair-share-cooldown = { $seconds ->
    [one] Podrás volver a compartir en { $seconds } segundo.
    *[other] Podrás volver a compartir en { $seconds } segundos.
}
crosshair-share-failed = No se pudo compartir la mira.

command-profile-name = perfil
command-profile-description = Muestra un perfil de VALORANT
profile-unranked = Sin clasificar
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = Máximo { $rank }
profile-level = Nivel { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = Partidas competitivas recientes
profile-no-matches = No hay partidas recientes
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = Competitivo

option-profile-user-name = usuario
option-profile-user-description = Usuario cuyo perfil quieres consultar
profile-user-not-sharing = Ese usuario no comparte su perfil.
profile-user-login-expired = Ese usuario debe iniciar sesión en Riot de nuevo.
profile-user-not-registered = Ese usuario no ha vinculado una cuenta de Riot.
setting-share-profile = Permitir que otros vean mi perfil con /perfil
profile-cooldown = { $seconds ->
    [one] Podrás ver otro perfil en { $seconds } segundo.
    *[other] Podrás ver otro perfil en { $seconds } segundos.
}

command-loadout-name = equipamiento
command-loadout-description = Muestra tus skins equipadas de VALORANT
loadout-group-sidearms = Pistolas
loadout-group-smgs-shotguns = Subfusiles y escopetas
loadout-group-rifles = Rifles
loadout-group-snipers-heavy = Francotiradores y armas pesadas
loadout-group-melee = Cuerpo a cuerpo
loadout-group-other = Otros
loadout-empty = No hay skins temáticas equipadas
loadout-video-placeholder = Inspecciona una skin equipada
loadout-video-selection-invalid = Este video ya no está disponible. Usa `/equipamiento` para elegir otro.

# top.gg vote
command-vote-name = vota
command-vote-description = Vota por BotFragg en top.gg
vote-description = Vota cada 12 horas para ayudar a que más jugadores encuentren BotFragg.
vote-not-configured = La votación no está configurada para este bot.
join-vote = Vota por BotFragg en top.gg para ayudar a que más jugadores lo encuentren.
moderation-unbanned = Ya no tienes prohibido usar BotFragg.
moderation-banned = Tienes prohibido usar BotFragg. Contacta con el propietario del bot si crees que es un error.
