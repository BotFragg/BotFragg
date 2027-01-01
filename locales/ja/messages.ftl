error-command-quota = コマンドの実行回数が上限に達しました。{ $timestamp }にもう一度お試しください。
error-command-failed = リクエストを処理できませんでした。もう一度お試しください。
error-unexpected-failure = { error-command-failed }

    _開発者いわく「自分のPCでは動く」。いいなあ、そのPC。_
error-bot-starting = ただいま起動中です。少し待ってからもう一度お試しください。
error-not-registered = まずは `/ログイン` でRiotアカウントを連携してください。
error-account-unavailable = このアカウントは利用できなくなりました。
error-riot-auth-temporarily-unavailable = 現在Riotの認証を利用できません。しばらくしてからもう一度お試しください。
error-riot-login-expired = Riotのセッションが切れました。`/ログイン` でもう一度ログインしてください。
error-riot-services-unavailable = 現在Riotのサービスを利用できません。しばらくしてからもう一度お試しください。

    _Riotのサーバーも離席ペナルティの対象ですか？_

common-direct-message = ダイレクトメッセージ
common-next = 次へ
common-no = いいえ
common-none-listed = なし
common-not-specified = 指定なし
common-page-of = { $page } / { $pages } ページ
common-previous = 前へ
common-type = 種類
common-unavailable = 利用不可
common-unknown = 不明
common-xp = XP
common-yes = はい

account-already-selected = **{ $username }** はすでにアクティブなアカウントです。
account-no-username = [ユーザー名なし]
account-not-found = 連携済みのアカウントにそのアカウントが見つかりませんでした。
account-switched = **{ $number }. { $username }** に切り替えました。
accounts-entry = { $number }. { $username }
accounts-none-left = 連携済みのアカウントはありません。
accounts-page = { $page }/{ $pages } ページ
accounts-page-invalid = 無効なページです。
accounts-title = 連携済みアカウント

component-button-other-owner = このボタンは別のユーザーのものです。コマンドを自分で実行してください。
component-button-unavailable = このボタンは利用できなくなりました。
component-select-other-owner = このメニューは別のユーザーのものです。
component-select-unavailable = このメニューは利用できなくなりました。

command-account-name = アカウント
command-account-description = アクティブなVALORANTアカウントを切り替える
command-accounts-name = アカウント一覧
command-accounts-description = 連携済みのVALORANTアカウントを表示する
command-alert-name = アラート
command-alert-description = ストアにスキンが登場したらDMで通知する
command-alerts-name = アラート一覧
command-alerts-description = スキンアラートを表示・管理する
command-balance-name = 残高
command-balance-description = VP、レディアナイト、キングダムクレジットを表示する
command-battlepass-name = バトルパス
command-battlepass-description = バトルパスの進行状況を表示する
command-botinfo-name = ボット情報
command-botinfo-description = BotFraggの情報を表示する
command-bundles-name = バンドル
command-bundles-description = ストアで販売中のバンドルを表示する
command-deletedata-name = データ削除
command-deletedata-description = BotFraggのデータを完全に削除する
command-donate-description = BotFraggの開発を支援する
command-help-name = ヘルプ
command-help-description = 利用可能なBotFraggのコマンドを表示する
command-links-name = リンク
command-links-description = 公式のBotFraggリンクを表示する
command-login-name = ログイン
command-login-description = Riotアカウントを接続する
command-logout-name = ログアウト
command-logout-description = アラートと設定を残したままログアウトする
command-missions-name = ミッション
command-missions-description = デイリーとウィークリーのミッションを表示する
command-nightmarket-name = ナイトマーケット
command-nightmarket-description = 開催中のナイトマーケットを表示する
command-penalties-name = ペナルティ
command-penalties-description = マッチメイキングのペナルティを表示する
command-ping-name = ピング
command-ping-description = BotFraggの現在のレイテンシを表示する
command-settings-name = 設定
command-settings-description = 設定を表示・変更する
command-settings-set-name = 変更
command-settings-set-description = 設定を変更する
command-settings-view-name = 確認
command-settings-view-description = 現在の設定を表示する
command-shop-name = ストア
command-shop-description = デイリーストアを表示する
command-testalerts-name = アラートテスト
command-testalerts-description = アラートのDMを受信できるか確認する

option-account-account-name = アカウント
option-alert-account-name = アカウント
option-alert-account-description = 1つまたはすべてのアカウントを選択します。空欄の場合は設定に従います。
option-account-account-description = 切り替える連携済みVALORANTアカウント
option-alert-skin-name = スキン
option-alert-skin-description = アラートを受け取るスキン
option-logout-account-name = アカウント
option-logout-account-description = ログアウトする連携済みVALORANTアカウント
option-deletedata-confirm-name = 確認
option-deletedata-confirm-description = データの完全削除を確認する
option-settings-set-setting-name = 設定項目
option-settings-set-setting-description = 変更する設定
option-shop-user-name = ユーザー
option-shop-user-description = 共有ストアを表示するユーザー

ping-title = 🏓 ポン
ping-websocket-latency = WebSocketレイテンシ
ping-database-latency = データベースレイテンシ

botinfo-title = { $name }について
botinfo-description = BotFraggは、ストア、残高、バトルパスの進行状況、アラートを確認できるVALORANTコンパニオンです。
botinfo-recent-commits = 最近のコミット
botinfo-commits-unavailable = 現在コミット履歴を取得できません。
botinfo-no-commits = コミットが見つかりません。
botinfo-commit = コミット
botinfo-commit-date = { $timestamp }
botinfo-community = コミュニティ
botinfo-servers = **サーバー:** { $count }
botinfo-registered-users = **登録ユーザー:** { $count }
botinfo-members = **メンバー:** { $count }
botinfo-channels = **チャンネル:** { $count }
botinfo-commands = **コマンド:** { $count }
botinfo-software = ソフトウェア
botinfo-source-lines = **ソース行数:** { $count }
botinfo-python = **Python:** { $version }
botinfo-discord-py = **discord.py:** { $version }
botinfo-process = プロセス
botinfo-os = **OS:** { $name }
botinfo-bot-uptime = **ボット稼働時間:** { $timestamp }
botinfo-system-uptime = **システム稼働時間:** { $timestamp }
botinfo-process-cpu = **プロセスCPU:** { $value }{ $unit }
botinfo-memory = **メモリ:** { $value }{ $unit }

help-title = BotFragg ヘルプ
help-intro = すべてのコマンドはスラッシュコマンド（`/`）として利用できます。
help-command-entry = { $command } — { $description }
help-category-commands = { $category }のコマンド
help-category-misc = その他
help-category-valorant = VALORANT
links-title = 🔗 リンク
links-description = 下のボタンからBotFraggのリソースにアクセスできます。
donate-title = 💜 BotFraggを応援する
donate-description = BotFraggは無料のオープンソースプロジェクトです。開発を応援していただける方は、下のボタンから支援方法を選んでください。

link-invite = BotFraggを招待
link-support = サポートサーバー
link-vote = BotFraggに投票
link-website = ウェブサイト
link-github = GitHubリポジトリ

staff-owner-only = このコマンドはボットの所有者専用です。

dev-maintenance-title = メンテナンス中
dev-maintenance-description = ただいまメンテナンス中です。しばらくしてからもう一度お試しください。
dev-maintenance-reason = 理由
dev-announcement-title = BotFraggからのお知らせ
dev-announcement-read-button = 既読にする
dev-announcement-read = お知らせを既読にしました。

alert-already-exists = **{ $skin }** はすでに通知リストに入っています。
alert-created = **{ $skin }** が登場したらお知らせします。
alert-control-invalid = このアラートの操作は無効です。
alert-no-longer-exists = このスキン通知はすでに解除されています。
alert-page-invalid = このアラートページは無効です。
alert-removed = 下のアカウントで **{ $skin }** の通知を解除しました。
alert-that-skin = このスキン
alert-unknown-skin = 不明なスキン
alert-skin-not-found = そのスキンが見つかりませんでした。候補から選んでみてください。
alert-skin-no-longer-in-catalog = このスキンはもう入手できません。
alert-test-message = テスト通知 · **{ $username }** · **{ $skin }**
    ストア更新　{ $timestamp }
alerts-empty = 設定済みのスキン通知はありません。
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = すべてのアカウント
setting-alert-all-accounts = 新規のスキン通知では、すべての連携アカウントを既定の対象にする
settings-toggle-placeholder = どの設定を変更しますか？
daily-shop-disable-button = 毎日のストア情報のDMを停止
daily-shop-disabled = 毎日のストア情報のDMを停止しました。スキン通知の設定はそのままです。
alerts-title = スキン通知一覧
alerts-remove-button = 通知を解除
alerts-credentials-expired = 下記のアカウントでRiotのセッションが切れました。ストアの確認と通知を再開するには、各アカウントでもう一度ログインしてください。
test-alerts-dm-failed = DMを送れませんでした。Discordのプライバシー設定を確認して、もう一度お試しください。
test-alerts-sent = テストメッセージを送りました。DMを確認してください。
test-alerts-generic-message = テスト通知が届きました！ DMならエイムはばっちりです。

alert-notification = **{ $username }** のデイリーストアに **{ $skin }** が登場しました！
    次の更新　{ $timestamp }

alert-notification-night-market = **{ $username }** のナイトマーケットに **{ $skin }** が登場しました！
    販売終了　{ $timestamp }

login-modal-title = Riotログインを完了
login-modal-label = ログインURL
login-modal-placeholder = ブラウザからURLを貼り付けてください
login-instructions-title = Riotにログイン
login-instructions = Riotアカウントを接続すると、ストア、残高、バトルパスの進行状況、アラートを確認できます。
login-instructions-step-1 = **1.** **Riotにログイン** を選択し、Riotのウェブサイトでサインインします。
login-instructions-step-2 = **2.** サインイン後、空白のページやエラーが表示される場合がありますが、これは想定どおりです。タブは開いたままにしてください。
login-instructions-step-3 = **3.** ブラウザのアドレスバーからURL全体をコピーします。
login-instructions-step-4 = **4.** **URLを貼り付け** を選択し、コピーしたURLを貼り付けて接続を完了します。
login-security-notice = URLのみを貼り付けてください。パスワードや確認コードは絶対に共有しないでください。
login-source-notice = BotFraggはオープンソースです: [BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) - データの取り扱いについては [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md) をご覧ください。BotFraggが役に立つ場合は、リポジトリへのスターを検討してください。
login-button = Riotにログイン
login-paste-button = URLを貼り付け
login-open-shop-button = ショップを開く
login-account-limit = アカウントは最大 { $max_accounts } 件まで連携できます。
login-account-already-linked = このRiotアカウントはすでに別のDiscordユーザーに連携されています。
login-code-missing = ログインコードが見つかりません。ブラウザのアドレスバーからURLをすべてコピーして、もう一度お試しください。
login-attempt-expired = このログイン試行は期限切れです。`/ログイン` を実行して再度お試しください。
login-code-rejected = Riotがログインコードを拒否しました。期限切れか、すでに使用済みの可能性があります。
login-nonce-mismatch = ログイン応答がこのログイン試行と一致しません。
login-token-no-account = Riotからアカウント識別子が返されませんでした。
login-account-details-unavailable = 現在Riotアカウントの詳細を取得できません。
login-account-details-missing = Riotアカウントの詳細を読み込めませんでした。
login-failed = ログインできませんでした。`/ログイン` でもう一度お試しください。
login-success = **{ $username }** としてログインしました。

logout-account-not-found = 連携済みのアカウントにそのアカウントが見つかりませんでした。
logout-success = **{ $username }** からログアウトしました。アラートと設定は保持されています。
deletedata-confirm-required = データを完全に削除するには、**確認** を **True** に設定してください。
deletedata-no-data = 削除するBotFraggのデータはありません。コマンドの運用ログは最大 { $days } 日間保持されます。モデレーション記録がある場合は、運営者が削除するまで保持されます。
deletedata-success = アカウントデータは完全に削除されました。コマンドの運用ログは最大 { $days } 日間保持されます。モデレーション記録がある場合は、運営者が削除するまで保持されます。

battlepass-summary = **{ $act }** は { $timestamp } に終了します
battlepass-current-act = 現在のアクト
battlepass-current-tier = 現在のティア
battlepass-next-reward = 次の報酬
battlepass-completed = バトルパス達成！ ごほうびに「ひと休み」をアンロックしました。
battlepass-unknown-reward = 不明な報酬
battlepass-radianite = レディアナイト
battlepass-reward-type-skin = ウェポンスキン
battlepass-reward-type-buddy = ガンバディ
battlepass-reward-type-player-card = プレイヤーカード
battlepass-reward-type-spray = スプレー
battlepass-reward-type-flex = フレックス
battlepass-reward-type-currency = 通貨
battlepass-reward-type-finished = 完了
battlepass-reward-type-unknown = 不明
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = ミッション
missions-empty = 有効なミッションはありません。
missions-group-expires = { $kind } · 期限: { $timestamp }
mission-group-daily = デイリーミッション
mission-group-weekly = ウィークリーミッション
mission-group-other = ミッション
missions-details-unavailable = ミッションの詳細を取得できません
mission-default = ミッション
missions-xp = { $xp } XP
missions-xp-unavailable = XPを取得できません
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = 進行状況を取得できません

penalties-title = マッチメイキングペナルティ
penalties-empty = **{ $player }** のペナルティは見つかりませんでした。
penalties-account = アカウント: **{ $player }**
penalties-expires = **期限:** { $expiry }
penalties-games-remaining = **残り試合数:** { $games }
penalties-platform-scope = **対象:** { $scope }
penalties-all-platforms = すべてのプラットフォーム
penalties-effects = **効果:** { $effects }
penalties-warning = **警告:** { $warning }
penalties-warning-tier = ティア { $tier }
penalties-unknown-infraction = 不明な違反
penalties-page-invalid = このペナルティページは無効です。
penalties-effect-delayed-penalty = 遅延ペナルティ
penalties-effect-game-ban = ゲームバン
penalties-effect-queue-delay = キュー遅延
penalties-effect-queue-restriction = キュー制限
penalties-effect-ranked-rating-penalty = ランクレーティングペナルティ
penalties-effect-riot-restriction = Riot制限
penalties-effect-riot-notification = Riot通知
penalties-effect-xp-multiplier = XP倍率
penalties-effect-premier-restriction = Premier制限
penalties-effect-warning = 警告

settings-view-title = 設定
settings-view-description = 下のメニューで変更したい設定を選ぶと、オンとオフが切り替わります。
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    オンにするには「はい」、オフにするには「いいえ」を選んでください。
settings-updated = 設定を保存しました。**{ $setting }** → **{ $value }**
settings-unknown-setting = 不明な設定です。
setting-daily-shop = 毎日のストア情報をDMで受け取る
setting-hide-ign = ゲーム内の名前を隠す
setting-night-market-alerts = 通知リストのスキンがナイトマーケットに登場したら知らせる
setting-share-shop = 他の人が /ストア で自分のストアを見られるようにする

shop-user-not-sharing = このユーザーは未登録か、ストアを共有していません。
shop-daily-header = **{ $username }** のデイリーストア · 更新 { $timestamp }
shop-night-market-header = **{ $username }** のナイトマーケット · 終了 { $timestamp }
shop-night-market-summary = 合計節約額: { $currency } **{ $total }** · 最大割引: **{ $percent }%**
shop-accessory-header = **{ $username }** のアクセサリーストア · 更新 { $timestamp }
shop-night-market-button = ナイトマーケット
shop-featured-bundles-button = 注目のバンドル
shop-accessory-button = アクセサリーストア
shop-skin-button = スキンストア
shop-account-select-placeholder = アカウントを切り替え
shop-skin-select-placeholder = 動画を見るスキンを選択
shop-available-until = 販売終了 { $timestamp }
shop-price-unavailable = 価格を取得できません
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = 注目のバンドル
shop-control-invalid = この操作は無効です。
shop-bundle-selection-invalid = このバンドルはもう入手できません。`/バンドル` をもう一度実行してください。
shop-featured-bundle-unavailable = このバンドルはもう入手できません。
shop-skin-selection-invalid = このスキンはもう入手できません。`/ストア` をもう一度実行してください。
shop-skin-unavailable = このスキンはもう入手できません。`/ストア` をもう一度実行してください。
shop-video-selection-invalid = この動画はもう利用できません。`/ストア` をもう一度実行してください。
skin-video-unavailable = この動画はもう利用できません。
skin-no-variants = このスキンで利用できるレベルまたはクロマの動画はありません。
skin-variant-select-placeholder = レベルまたはクロマを選択
skin-variant-prompt = { $skin } のレベルまたはクロマの動画を選択してください。
shop-account-selection-invalid = このアカウントの選択は無効です。
shop-night-market-none = **現在利用できるナイトマーケットはありません。**
shop-accessory-all-owned = 現在利用できるアクセサリーはありません。
skin-level = レベル
skin-chroma = クロマ

bundles-currently-featured = 現在ストアで販売中のバンドルです。
bundles-title = 注目のバンドル
bundles-none-featured = 現在販売中のバンドルはありません。
bundles-select-placeholder = バンドルを選択
bundles-price = バンドル価格: { $price }
bundles-omitted = { $count ->
   *[other] ほか { $count } 件のバンドルは表示されていません。
}
bundles-unmatched-items = { $count ->
   *[other] { $count } 件のバンドルアイテムを特定できませんでした。
}
bundles-hidden-items = { $count ->
   *[other] Discordのサイズ制限により、ほか { $count } 件のバンドルアイテムは表示されていません。
}

balance-summary = 残高
balance-vp = VALORANTポイント
balance-rp = レディアナイトポイント
balance-kc = キングダムクレジット

command-status-name = ステータス
command-status-description = 指定したリージョンのVALORANTサービス状態を表示する
option-status-region-name = リージョン
option-status-region-description = 確認するリージョン（デフォルトはアカウントのリージョン）
status-title = VALORANTのステータス — { $region }
status-all-clear = 現在発生中の障害やメンテナンスは報告されていません。
status-more = { $count ->
   *[other] ほか { $count } 件の項目は表示されていません。
}

command-crosshair-name = クロスヘア
command-crosshair-description = ゲーム内のクロスヘアを表示・コピーする
command-crosshair-view-name = 表示
command-crosshair-view-description = クロスヘアプロフィール、エクスポートコード、プレビューを表示する
crosshair-title = クロスヘア — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = クロスヘアプロフィールを選択
crosshair-current-profile = 現在のプロフィール
crosshair-more-profiles = ほか { $count } 件のプロフィールは表示されていません
crosshair-unavailable = クロスヘア設定を読み込めませんでした。しばらくしてからもう一度お試しください。

crosshair-share-button = 共有
crosshair-refresh-button = 更新
crosshair-share-preview-description = このチャンネルに投稿される内容は次のとおりです。
crosshair-share-post = 投稿
crosshair-share-cancel = キャンセル
crosshair-share-success = クロスヘアを共有しました。
crosshair-share-cancelled = 共有をキャンセルしました。
crosshair-share-guild-only = クロスヘアはサーバーのチャンネルでのみ共有できます。
crosshair-share-no-permission = BotFraggはこのチャンネルに画像を投稿できません。
crosshair-share-cooldown = あと{ $seconds }秒でまた共有できます。
crosshair-share-failed = クロスヘアを共有できませんでした。

command-profile-name = プロフィール
command-profile-description = VALORANTプロフィールを表示する
profile-unranked = アンランク
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = 最高ランク: { $rank }
profile-level = レベル { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = 最近のコンペティティブマッチ
profile-no-matches = 最近のマッチはありません
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = コンペティティブ

option-profile-user-name = ユーザー
option-profile-user-description = プロフィールを表示するユーザー
profile-user-not-sharing = そのユーザーはプロフィールを共有していません。
profile-user-login-expired = そのユーザーはRiotへの再ログインが必要です。
profile-user-not-registered = そのユーザーはRiotアカウントを連携していません。
setting-share-profile = 他の人が /プロフィール で自分のプロフィールを見られるようにする
profile-cooldown = 別のプロフィールはあと{ $seconds }秒で表示できます。

command-loadout-name = ロードアウト
command-loadout-description = 装備中のVALORANTスキンを表示する
loadout-group-sidearms = サイドアーム
loadout-group-smgs-shotguns = SMG・ショットガン
loadout-group-rifles = ライフル
loadout-group-snipers-heavy = スナイパー・ヘビー
loadout-group-melee = 近接
loadout-group-other = その他
loadout-empty = テーマスキンは装備されていません
loadout-video-placeholder = 装備中のスキンを選択
loadout-video-selection-invalid = この動画はもう見られません。`/ロードアウト` で別の動画を選んでください。

# top.gg vote
command-vote-name = 投票
command-vote-description = top.ggでBotFraggに投票
vote-description = 12時間ごとに投票して、より多くのプレイヤーがBotFraggを見つけられるようにしましょう。
vote-not-configured = このボットでは投票が設定されていません。
join-vote = top.ggでBotFraggに投票して、より多くのプレイヤーに見つけてもらいましょう。
moderation-unbanned = BotFraggの利用禁止は解除されました。
moderation-banned = BotFraggの利用が禁止されています。誤りだと思う場合は、ボットの所有者に連絡してください。
