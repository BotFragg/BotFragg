error-command-quota = Você usou muitos comandos seguidos. Tente de novo { $timestamp }.
error-command-failed = Não consegui concluir seu pedido. Tente de novo.
error-unexpected-failure = { error-command-failed }

    _Meu dev disse que na máquina dele funciona. Sorte da máquina._
error-bot-starting = Ainda estou iniciando. Tente de novo daqui a pouco.
error-not-registered = Primeiro, use `/entrar` para vincular sua conta da Riot.
error-account-unavailable = Esta conta não está mais disponível.
error-riot-auth-temporarily-unavailable = A autenticação da Riot está temporariamente indisponível. Tente novamente mais tarde.
error-riot-login-expired = Sua sessão da Riot expirou. Use `/entrar` para entrar de novo.
error-riot-services-unavailable = Os serviços da Riot estão indisponíveis no momento. Tente novamente mais tarde.

    _A Riot também dá penalidade por AFK pros próprios servidores?_

common-direct-message = Mensagem direta
common-next = Próxima
common-no = Não
common-none-listed = Nenhum item listado
common-not-specified = Não especificado
common-page-of = Página { $page } de { $pages }
common-previous = Anterior
common-type = Tipo
common-unavailable = Indisponível
common-unknown = Desconhecido
common-xp = XP
common-yes = Sim

account-already-selected = **{ $username }** já é sua conta ativa.
account-no-username = [Sem nome de usuário]
account-not-found = Não encontrei essa conta entre suas contas vinculadas.
account-switched = Agora você está usando **{ $number }. { $username }**.
accounts-entry = { $number }. { $username }
accounts-none-left = Você não tem contas vinculadas.
accounts-page = Página { $page }/{ $pages }
accounts-page-invalid = Esta página é inválida.
accounts-title = Suas contas vinculadas

component-button-other-owner = Este botão pertence a outro usuário. Execute o comando você mesmo.
component-button-unavailable = Este botão não está mais disponível.
component-select-other-owner = Este menu pertence a outro usuário.
component-select-unavailable = Este menu não está mais disponível.

command-account-name = conta
command-account-description = Troque sua conta ativa do VALORANT
command-accounts-name = contas
command-accounts-description = Veja suas contas do VALORANT vinculadas
command-alert-name = alerta
command-alert-description = Receba uma mensagem direta quando uma skin aparecer na sua loja
command-alerts-name = alertas
command-alerts-description = Veja e gerencie seus alertas de skins
command-balance-name = saldo
command-balance-description = Veja seu saldo de VP, Radianita e Créditos Kingdom
command-battlepass-name = passe-de-batalha
command-battlepass-description = Veja seu progresso no passe de batalha
command-botinfo-name = sobre
command-botinfo-description = Veja informações sobre o BotFragg
command-bundles-name = pacotes
command-bundles-description = Veja os pacotes em destaque na loja
command-deletedata-name = excluir-dados
command-deletedata-description = Exclua permanentemente seus dados do BotFragg
command-donate-description = Apoie o desenvolvimento do BotFragg
command-help-name = ajuda
command-help-description = Veja os comandos disponíveis do BotFragg
command-links-name = links
command-links-description = Veja os links oficiais do BotFragg
command-login-name = entrar
command-login-description = Conecte sua conta Riot
command-logout-name = sair
command-logout-description = Desconecte sua conta sem remover alertas e configurações
command-missions-name = missões
command-missions-description = Veja suas missões diárias e semanais
command-nightmarket-name = mercado-noturno
command-nightmarket-description = Veja seu Mercado Noturno, quando estiver disponível
command-penalties-name = penalidades
command-penalties-description = Veja suas penalidades de pareamento
command-ping-name = ping
command-ping-description = Veja a latência atual do BotFragg
command-settings-name = configurações
command-settings-description = Veja ou altere suas configurações
command-settings-set-name = definir
command-settings-set-description = Altere uma configuração
command-settings-view-name = ver
command-settings-view-description = Veja suas configurações atuais
command-shop-name = loja
command-shop-description = Veja sua loja diária
command-testalerts-name = testar-alertas
command-testalerts-description = Verifique se as mensagens diretas de alerta podem ser enviadas

option-account-account-name = conta
option-alert-account-name = conta
option-alert-account-description = Escolha uma conta ou todas. Deixe em branco para usar suas configurações.
option-account-account-description = Conta do VALORANT vinculada para a qual você quer trocar
option-alert-skin-name = skin
option-alert-skin-description = Skin para a qual você quer receber um alerta
option-logout-account-name = conta
option-logout-account-description = Conta do VALORANT vinculada da qual você quer sair
option-deletedata-confirm-name = confirmar
option-deletedata-confirm-description = Confirme a exclusão permanente dos seus dados
option-settings-set-setting-name = configuração
option-settings-set-setting-description = Configuração que você quer alterar
option-shop-user-name = usuário
option-shop-user-description = Usuário cuja loja compartilhada você quer ver

ping-title = 🏓 Pong
ping-websocket-latency = Latência do WebSocket
ping-database-latency = Latência do banco de dados

botinfo-title = Sobre { $name }
botinfo-description = O BotFragg é um bot de VALORANT para consultar sua loja, saldo, progresso no passe de batalha e alertas.
botinfo-recent-commits = Commits recentes
botinfo-commits-unavailable = O histórico de commits está indisponível no momento.
botinfo-no-commits = Nenhum commit encontrado.
botinfo-commit = Commit
botinfo-commit-date = { $timestamp }
botinfo-community = Comunidade
botinfo-servers = **Servidores:** { $count }
botinfo-registered-users = **Usuários registrados:** { $count }
botinfo-members = **Membros:** { $count }
botinfo-channels = **Canais:** { $count }
botinfo-commands = **Comandos:** { $count }
botinfo-software = Software
botinfo-source-lines = **Linhas de código:** { $count }
botinfo-python = **Python:** { $version }
botinfo-discord-py = **discord.py:** { $version }
botinfo-process = Processo
botinfo-os = **Sistema operacional:** { $name }
botinfo-bot-uptime = **Tempo ativo do bot:** { $timestamp }
botinfo-system-uptime = **Tempo ativo do sistema:** { $timestamp }
botinfo-process-cpu = **CPU do processo:** { $value }{ $unit }
botinfo-memory = **Memória:** { $value }{ $unit }

help-title = Ajuda do BotFragg
help-intro = Todos os comandos estão disponíveis como comandos de barra (`/`).
help-command-entry = { $command } — { $description }
help-category-commands = Comandos: { $category }
help-category-misc = Diversos
help-category-valorant = VALORANT
links-title = 🔗 Links
links-description = Use os botões abaixo para acessar os recursos do BotFragg.
donate-title = 💜 Apoie o BotFragg
donate-description = O BotFragg é gratuito e de código aberto. Se quiser ajudar no desenvolvimento, escolha uma opção abaixo.

link-invite = Convidar o BotFragg
link-support = Servidor de suporte
link-vote = Votar no BotFragg
link-website = Site
link-github = Repositório no GitHub

staff-owner-only = Este comando é restrito ao proprietário do bot.

dev-maintenance-title = Manutenção em andamento
dev-maintenance-description = Estou em manutenção. Tente de novo daqui a pouco.
dev-maintenance-reason = Motivo
dev-announcement-title = Novidades do BotFragg
dev-announcement-read-button = Marcar como lida
dev-announcement-read = Pronto! Marquei a mensagem como lida.

alert-already-exists = Você já tem um alerta para **{ $skin }**.
alert-created = Vou te avisar quando **{ $skin }** aparecer.
alert-control-invalid = Este controle de alerta é inválido.
alert-no-longer-exists = Este alerta não existe mais.
alert-page-invalid = Esta página de alertas é inválida.
alert-removed = Removi o alerta de **{ $skin }** da conta abaixo.
alert-that-skin = esta skin
alert-unknown-skin = Skin desconhecida
alert-skin-not-found = Não encontrei essa skin. Tente escolher uma das sugestões.
alert-skin-no-longer-in-catalog = Esta skin não está mais disponível.
alert-test-message = Alerta de teste · **{ $username }** · **{ $skin }**
    A loja muda { $timestamp }
alerts-empty = Você não tem alertas ativos.
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = Todas as contas
setting-alert-all-accounts = Criar novos alertas para todas as minhas contas vinculadas por padrão
settings-toggle-placeholder = O que você quer mudar?
daily-shop-disable-button = Desativar DMs diárias da loja
daily-shop-disabled = Não vou mais te enviar a loja diária por DM. Seus alertas de skins continuam iguais.
alerts-title = Seus alertas
alerts-remove-button = Remover alerta
alerts-credentials-expired = A sessão da Riot expirou nas contas abaixo. Entre de novo em cada uma para que eu possa conferir a loja e enviar seus alertas.
test-alerts-dm-failed = Não consegui te enviar uma DM. Confira suas configurações de privacidade no Discord e tente de novo.
test-alerts-sent = Enviei uma mensagem de teste. Dá uma olhada nas suas DMs!
test-alerts-generic-message = O alerta de teste chegou! Pelo visto, minha mira é melhor nas DMs.

alert-notification = **{ $skin }** chegou à loja diária de **{ $username }**! A loja muda { $timestamp }.

alert-notification-night-market = **{ $skin }** apareceu no Mercado Noturno de **{ $username }**! A oferta termina { $timestamp }.

login-modal-title = Concluir login da Riot
login-modal-label = URL de login
login-modal-placeholder = Cole aqui a URL do seu navegador
login-instructions-title = Faça login na Riot
login-instructions = Conecte sua conta Riot para consultar sua loja, saldo, progresso no passe de batalha e alertas.
login-instructions-step-1 = **1.** Selecione **Entrar na Riot** e faça login no site da Riot.
login-instructions-step-2 = **2.** Após fazer login, pode aparecer uma página em branco ou um erro. Isso é esperado. Mantenha a aba aberta.
login-instructions-step-3 = **3.** Copie a URL completa da barra de endereço do navegador.
login-instructions-step-4 = **4.** Selecione **Colar URL** e cole a URL copiada para concluir a conexão.
login-security-notice = Cole somente a URL. Nunca compartilhe sua senha nem seus códigos de verificação.
login-source-notice = O BotFragg é de código aberto: [BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) - veja [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md) para saber como seus dados são tratados. Se o BotFragg for útil para você, considere dar uma estrela ao repositório.
login-button = Entrar na Riot
login-paste-button = Colar URL
login-open-shop-button = Abrir minha loja
login-account-limit = Você pode vincular no máximo { $max_accounts } contas.
login-account-already-linked = Esta conta Riot já está vinculada a outro usuário do Discord.
login-code-missing = Não encontrei o código de login. Copie a URL completa da barra de endereços e tente de novo.
login-attempt-expired = Esta tentativa de login expirou. Execute `/entrar` para tentar novamente.
login-code-rejected = A Riot rejeitou o código de login. Ele pode ter expirado ou já ter sido usado.
login-nonce-mismatch = A resposta do login não corresponde a esta tentativa.
login-token-no-account = A Riot não retornou um identificador de conta.
login-account-details-unavailable = Os dados da conta Riot estão indisponíveis no momento.
login-account-details-missing = Não foi possível carregar os dados da conta Riot.
login-failed = Não consegui fazer o login. Tente de novo com `/entrar`.
login-success = Você entrou como **{ $username }**.

logout-account-not-found = Não encontrei essa conta entre suas contas vinculadas.
logout-success = A conta **{ $username }** foi desconectada. Seus alertas e configurações foram mantidos.
deletedata-confirm-required = Defina **confirmar** como **Verdadeiro** para excluir permanentemente seus dados.
deletedata-no-data = Não há dados do BotFragg para excluir. Os registros operacionais de comandos são mantidos por até { $days } dias. Os registros de moderação, se houver, são mantidos até que um operador os remova.
deletedata-success = Os dados da sua conta foram excluídos permanentemente. Os registros operacionais de comandos são mantidos por até { $days } dias. Os registros de moderação, se houver, são mantidos até que um operador os remova.

battlepass-summary = **{ $act }** termina em { $timestamp }
battlepass-current-act = Ato atual
battlepass-current-tier = Nível atual
battlepass-next-reward = Próxima recompensa
battlepass-completed = Passe de batalha concluído! Você desbloqueou um descanso merecido.
battlepass-unknown-reward = Recompensa desconhecida
battlepass-radianite = Radianita
battlepass-reward-type-skin = Skin de arma
battlepass-reward-type-buddy = Chaveiro
battlepass-reward-type-player-card = Cartão de jogador
battlepass-reward-type-spray = Spray
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = Moeda
battlepass-reward-type-finished = Concluído
battlepass-reward-type-unknown = Desconhecido
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = Suas missões
missions-empty = Você não tem missões ativas.
missions-group-expires = { $kind } · Expira em { $timestamp }
mission-group-daily = Missões diárias
mission-group-weekly = Missões semanais
mission-group-other = Missões
missions-details-unavailable = Detalhes das missões indisponíveis
mission-default = Missão
missions-xp = { $xp } XP
missions-xp-unavailable = XP indisponível
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = Progresso indisponível

penalties-title = Penalidades de pareamento
penalties-empty = Nenhuma penalidade foi encontrada para **{ $player }**.
penalties-account = Conta: **{ $player }**
penalties-expires = **Expira:** { $expiry }
penalties-games-remaining = **Partidas restantes:** { $games }
penalties-platform-scope = **Aplica-se a:** { $scope }
penalties-all-platforms = Todas as plataformas
penalties-effects = **Efeitos:** { $effects }
penalties-warning = **Aviso:** { $warning }
penalties-warning-tier = Nível { $tier }
penalties-unknown-infraction = Infração desconhecida
penalties-page-invalid = Esta página de penalidades é inválida.
penalties-effect-delayed-penalty = Penalidade adiada
penalties-effect-game-ban = Banimento do jogo
penalties-effect-queue-delay = Atraso na fila
penalties-effect-queue-restriction = Restrição de fila
penalties-effect-ranked-rating-penalty = Penalidade de pontos de classificação
penalties-effect-riot-restriction = Restrição da Riot
penalties-effect-riot-notification = Notificação da Riot
penalties-effect-xp-multiplier = Multiplicador de XP
penalties-effect-premier-restriction = Restrição do Premier
penalties-effect-warning = Aviso

settings-view-title = Suas configurações
settings-view-description = Escolha uma opção abaixo para ativar ou desativar.
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    Escolha Sim para ativar essa opção ou Não para desativar.
settings-updated = Pronto! **{ $setting }** → **{ $value }**
settings-unknown-setting = Configuração desconhecida.
setting-daily-shop = Receber minha loja diária por DM
setting-hide-ign = Ocultar meu nome no jogo
setting-night-market-alerts = Me avisar quando uma skin que procuro aparecer no Mercado Noturno
setting-share-shop = Permitir que outras pessoas vejam minha loja com /loja

shop-user-not-sharing = Este usuário não está registrado ou não compartilhou a loja.
shop-daily-header = Loja diária de **{ $username }** (renova em { $timestamp })
shop-night-market-header = Mercado Noturno de **{ $username }** (termina em { $timestamp })
shop-night-market-summary = Economia total: { $currency } **{ $total }** · Melhor desconto: **{ $percent }%**
shop-accessory-header = Loja de acessórios de **{ $username }** (renova em { $timestamp })
shop-night-market-button = Mercado Noturno
shop-featured-bundles-button = Pacotes em destaque
shop-accessory-button = Loja de acessórios
shop-skin-button = Loja de skins
shop-account-select-placeholder = Trocar de conta
shop-skin-select-placeholder = Selecione uma skin para ver seus vídeos
shop-available-until = A oferta termina { $timestamp }
shop-price-unavailable = Preço indisponível
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = Pacote em destaque
shop-control-invalid = Este controle é inválido.
shop-bundle-selection-invalid = Este pacote não está mais disponível. Execute `/pacotes` novamente.
shop-featured-bundle-unavailable = Este pacote não está mais disponível.
shop-skin-selection-invalid = Esta skin não está mais disponível. Execute `/loja` novamente.
shop-skin-unavailable = Esta skin não está mais disponível. Execute `/loja` novamente.
shop-video-selection-invalid = Este vídeo não está mais disponível. Execute `/loja` novamente.
skin-video-unavailable = Este vídeo não está mais disponível.
skin-no-variants = Não há vídeos de níveis ou variantes disponíveis para esta skin.
skin-variant-select-placeholder = Selecione um nível ou variante
skin-variant-prompt = Selecione um vídeo de nível ou variante para { $skin }.
shop-account-selection-invalid = Esta seleção de conta é inválida.
shop-night-market-none = **Nenhum Mercado Noturno está disponível no momento.**
shop-accessory-all-owned = Não há acessórios disponíveis no momento.
skin-level = Nível
skin-chroma = Variante

bundles-currently-featured = Pacotes atualmente em destaque na loja.
bundles-title = Pacotes em destaque
bundles-none-featured = Nenhum pacote está em destaque no momento.
bundles-select-placeholder = Selecione um pacote
bundles-price = Preço do pacote: { $price }
bundles-omitted = { $count ->
    [1] 1 pacote adicional não está sendo exibido.
   *[other] { $count } pacotes adicionais não estão sendo exibidos.
}
bundles-unmatched-items = { $count ->
    [1] 1 item do pacote não pôde ser identificado.
   *[other] { $count } itens do pacote não puderam ser identificados.
}
bundles-hidden-items = { $count ->
    [1] 1 item adicional do pacote não está sendo exibido devido aos limites do Discord.
   *[other] { $count } itens adicionais do pacote não estão sendo exibidos devido aos limites do Discord.
}

balance-summary = Seu saldo
balance-vp = Pontos de VALORANT
balance-rp = Pontos de Radianita
balance-kc = Créditos Kingdom

command-status-name = status
command-status-description = Mostra o status dos serviços do VALORANT para uma região
option-status-region-name = região
option-status-region-description = Região a verificar (padrão: a da sua conta)
status-title = Status do VALORANT — { $region }
status-all-clear = Nenhum incidente ou manutenção ativa foi reportado.
status-more = { $count ->
    [one] 1 entrada adicional não é exibida.
   *[other] { $count } entradas adicionais não são exibidas.
}

command-crosshair-name = mira
command-crosshair-description = Veja e copie suas miras do jogo
command-crosshair-view-name = ver
command-crosshair-view-description = Mostra o perfil da mira, o código de exportação e a prévia
crosshair-title = Mira — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = Escolha um perfil de mira
crosshair-current-profile = Perfil atual
crosshair-more-profiles = { $count ->
    [one] Mais 1 perfil ficou de fora
    *[other] Mais { $count } perfis ficaram de fora
}
crosshair-unavailable = Não foi possível carregar suas configurações de mira. Tente novamente mais tarde.
crosshair-share-button = Compartilhar
crosshair-refresh-button = Atualizar
crosshair-share-preview-description = É exatamente isto que será publicado neste canal.
crosshair-share-post = Publicar
crosshair-share-cancel = Cancelar
crosshair-share-success = Mira compartilhada.
crosshair-share-cancelled = Compartilhamento cancelado.
crosshair-share-guild-only = Miras só podem ser compartilhadas em um canal de servidor.
crosshair-share-no-permission = BotFragg não pode publicar imagens neste canal.
crosshair-share-cooldown = { $seconds ->
    [one] Você pode compartilhar de novo em { $seconds } segundo.
    *[other] Você pode compartilhar de novo em { $seconds } segundos.
}
crosshair-share-failed = Não foi possível compartilhar a mira.

command-profile-name = perfil
command-profile-description = Mostra um perfil do VALORANT
profile-unranked = Sem classificação
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = Pico { $rank }
profile-level = Nível { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = Partidas competitivas recentes
profile-no-matches = Nenhuma partida recente
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = Competitivo

option-profile-user-name = usuário
option-profile-user-description = Usuário cujo perfil você quer ver
profile-user-not-sharing = Esse usuário não compartilha o perfil.
profile-user-login-expired = Esse usuário precisa entrar no Riot novamente.
profile-user-not-registered = Esse usuário não vinculou uma conta Riot.
setting-share-profile = Permitir que outras pessoas vejam meu perfil com /perfil
profile-cooldown = { $seconds ->
    [one] Você pode ver outro perfil em { $seconds } segundo.
    *[other] Você pode ver outro perfil em { $seconds } segundos.
}

command-loadout-name = equipamento
command-loadout-description = Mostra as skins de VALORANT equipadas
loadout-group-sidearms = Pistolas
loadout-group-smgs-shotguns = Submetralhadoras e escopetas
loadout-group-rifles = Fuzis
loadout-group-snipers-heavy = Snipers e armas pesadas
loadout-group-melee = Corpo a corpo
loadout-group-other = Outros
loadout-empty = Nenhuma skin temática equipada
loadout-video-placeholder = Inspecionar uma skin equipada
loadout-video-selection-invalid = Esse vídeo não está mais disponível. Use `/equipamento` para escolher outro.

# top.gg vote
command-vote-name = votar
command-vote-description = Vote no BotFragg no top.gg
vote-description = Vote a cada 12 horas para ajudar mais jogadores a encontrar o BotFragg.
vote-not-configured = A votação não está configurada para este bot.
join-vote = Vote no BotFragg no top.gg para ajudar mais jogadores a encontrá-lo.
moderation-unbanned = Você não está mais banido de usar o BotFragg.
moderation-banned = Você está banido de usar o BotFragg. Entre em contato com o dono do bot se achar que isso é um erro.
