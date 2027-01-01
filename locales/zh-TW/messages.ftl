error-command-quota = 你連續使用了太多次指令，請{ $timestamp }再試。
error-command-failed = 我沒能完成這次請求，請再試一次。
error-unexpected-failure = { error-command-failed }

    _開發者說：「在我電腦上明明就能跑啊。」真羨慕那台電腦。_
error-bot-starting = 我還在啟動，稍等一下再試吧。
error-not-registered = 請先用 `/登入` 連結你的 Riot 帳號。
error-account-unavailable = 此帳號已無法使用。
error-riot-auth-temporarily-unavailable = Riot 驗證目前無法使用，請稍後再試。
error-riot-login-expired = 你的 Riot 登入已過期，請用 `/登入` 重新登入。
error-riot-services-unavailable = Riot 服務目前無法使用，請稍後再試。

    _Riot 自家的伺服器掛網也會被罰嗎？_

common-direct-message = 私訊
common-next = 下一頁
common-no = 否
common-none-listed = 未列出
common-not-specified = 未指定
common-page-of = 第 { $page } 頁，共 { $pages } 頁
common-previous = 上一頁
common-type = 類型
common-unavailable = 無法使用
common-unknown = 未知
common-xp = XP
common-yes = 是

account-already-selected = **{ $username }** 已是你的使用中帳號。
account-no-username = [無使用者名稱]
account-not-found = 我在你連結的帳號中找不到這個帳號。
account-switched = 已切換至 **{ $number }. { $username }**。
accounts-entry = { $number }. { $username }
accounts-none-left = 你沒有已連結的帳號。
accounts-page = 第 { $page }/{ $pages } 頁
accounts-page-invalid = 頁碼無效。
accounts-title = 你的已連結帳號

component-button-other-owner = 這個按鈕屬於其他使用者，請自行執行指令。
component-button-unavailable = 這個按鈕已無法使用。
component-select-other-owner = 這個選單屬於其他使用者。
component-select-unavailable = 這個選單已無法使用。

command-account-name = 切換帳號
command-account-description = 切換你使用中的 VALORANT 帳號
command-accounts-name = 帳號清單
command-accounts-description = 查看你已連結的 VALORANT 帳號
command-alert-name = 造型通知
command-alert-description = 造型出現在你的商店時以私訊通知你
command-alerts-name = 通知管理
command-alerts-description = 查看並管理你的造型通知
command-balance-name = 餘額
command-balance-description = 查看你的 VP、輻能點數與王國幣
command-battlepass-name = 通行證
command-battlepass-description = 查看你的戰鬥通行證進度
command-botinfo-name = 機器人資訊
command-botinfo-description = 查看 BotFragg 的相關資訊
command-bundles-name = 組合包
command-bundles-description = 查看商店目前精選的組合包
command-deletedata-name = 刪除資料
command-deletedata-description = 永久刪除你的 BotFragg 資料
command-donate-description = 支持 BotFragg 的開發
command-help-name = 說明
command-help-description = 查看 BotFragg 可用的指令
command-links-name = 連結
command-links-description = 查看 BotFragg 的官方連結
command-login-name = 登入
command-login-description = 連結你的 Riot 帳號
command-logout-name = 登出
command-logout-description = 移除登入狀態但保留通知與設定
command-missions-name = 任務
command-missions-description = 查看你的每日與每週任務
command-nightmarket-name = 夜市
command-nightmarket-description = 查看你的夜市（開放時）
command-penalties-name = 懲罰
command-penalties-description = 查看你的配對懲罰
command-ping-name = 延遲
command-ping-description = 查看 BotFragg 目前的延遲
command-settings-name = 設定
command-settings-description = 查看或變更你的設定
command-settings-set-name = 變更
command-settings-set-description = 變更一項設定
command-settings-view-name = 檢視
command-settings-view-description = 查看你目前的設定
command-shop-name = 商店
command-shop-description = 查看你的每日商店
command-testalerts-name = 測試通知
command-testalerts-description = 驗證通知私訊是否能送達

option-account-account-name = 帳號
option-alert-account-name = 帳號
option-alert-account-description = 選擇一個或所有帳號。留空則套用你的設定。
option-account-account-description = 要切換的已連結 VALORANT 帳號
option-alert-skin-name = 造型
option-alert-skin-description = 要接收通知的造型
option-logout-account-name = 帳號
option-logout-account-description = 要登出的已連結 VALORANT 帳號
option-deletedata-confirm-name = 確認
option-deletedata-confirm-description = 確認永久刪除你的資料
option-settings-set-setting-name = 設定項目
option-settings-set-setting-description = 要變更的設定
option-shop-user-name = 使用者
option-shop-user-description = 要查看其分享商店的使用者

ping-title = 🏓 Pong
ping-websocket-latency = WebSocket 延遲
ping-database-latency = 資料庫延遲

botinfo-title = 關於 { $name }
botinfo-description = BotFragg 是 VALORANT 的夥伴工具，可查看你的商店、餘額、戰鬥通行證進度與通知。
botinfo-recent-commits = 最近的提交
botinfo-commits-unavailable = 提交紀錄目前無法取得。
botinfo-no-commits = 找不到提交紀錄。
botinfo-commit = 提交
botinfo-commit-date = { $timestamp }
botinfo-community = 社群
botinfo-servers = **伺服器：** { $count }
botinfo-registered-users = **註冊使用者：** { $count }
botinfo-members = **成員：** { $count }
botinfo-channels = **頻道：** { $count }
botinfo-commands = **指令：** { $count }
botinfo-software = 軟體
botinfo-source-lines = **原始碼行數：** { $count }
botinfo-python = **Python：** { $version }
botinfo-discord-py = **discord.py：** { $version }
botinfo-process = 處理程序
botinfo-os = **作業系統：** { $name }
botinfo-bot-uptime = **機器人運行時間：** { $timestamp }
botinfo-system-uptime = **系統運行時間：** { $timestamp }
botinfo-process-cpu = **處理程序 CPU：** { $value }{ $unit }
botinfo-memory = **記憶體：** { $value }{ $unit }

help-title = BotFragg 說明
help-intro = 所有指令皆可透過斜線指令（`/`）使用。
help-command-entry = { $command } — { $description }
help-category-commands = { $category } 指令
help-category-misc = 其他
help-category-valorant = VALORANT
links-title = 🔗 連結
links-description = 使用下方按鈕前往 BotFragg 的相關資源。
donate-title = 💜 支持 BotFragg
donate-description = BotFragg 免費且開放原始碼。如果你想支持開發，可以在下方選擇贊助方式。

link-invite = 邀請 BotFragg
link-support = 支援伺服器
link-vote = 為 BotFragg 投票
link-website = 網站
link-github = GitHub 儲存庫

staff-owner-only = 此指令僅限機器人擁有者使用。

dev-maintenance-title = 維護中
dev-maintenance-description = 我正在維護中，請稍後再試。
dev-maintenance-reason = 維護原因
dev-announcement-title = 來自 BotFragg 的消息
dev-announcement-read-button = 標示為已讀
dev-announcement-read = 已將這則訊息標示為已讀。

alert-already-exists = 你已經為 **{ $skin }** 設定通知了。
alert-created = **{ $skin }** 上架時，我會通知你。
alert-control-invalid = 此通知控制項無效。
alert-no-longer-exists = 此通知已不存在。
alert-page-invalid = 此通知頁面無效。
alert-removed = 我已取消以下帳號的 **{ $skin }** 通知。
alert-that-skin = 此造型
alert-unknown-skin = 未知造型
alert-skin-not-found = 我找不到這款造型，試試從建議清單選一款吧。
alert-skin-no-longer-in-catalog = 此造型已無法取得。
alert-test-message = 測試通知 · **{ $username }** · **{ $skin }**
    商店將在 { $timestamp } 更新
alerts-empty = 你沒有使用中的通知。
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = 所有帳號
setting-alert-all-accounts = 預設為所有已連結的帳號設定新造型通知
settings-toggle-placeholder = 想變更哪項設定？
daily-shop-disable-button = 關閉每日商店私訊
daily-shop-disabled = 我不會再傳送每日商店私訊給你。造型通知設定維持不變。
alerts-title = 你的通知
alerts-remove-button = 移除通知
alerts-credentials-expired = 以下帳號的 Riot 登入已過期。請逐一重新登入，我就能繼續查看商店並傳送通知給你。
test-alerts-dm-failed = 我無法傳送私訊給你。請檢查 Discord 的隱私設定後再試。
test-alerts-sent = 我傳了一則測試訊息，快去看看你的私訊吧！
test-alerts-generic-message = 測試通知送達！看來我在私訊裡還滿準的。

alert-notification = **{ $username }** 的每日商店出現了 **{ $skin }**！商店將在 { $timestamp } 更新。

alert-notification-night-market = **{ $username }** 的夜市出現了 **{ $skin }**！優惠將在 { $timestamp } 結束。

login-modal-title = 完成 Riot 登入
login-modal-label = 登入網址
login-modal-placeholder = 貼上瀏覽器中的網址
login-instructions-title = 登入 Riot
login-instructions = 連結你的 Riot 帳號以查看商店、餘額、戰鬥通行證進度與通知。
login-instructions-step-1 = **1.** 選擇 **登入 Riot** 並在 Riot 網站上登入。
login-instructions-step-2 = **2.** 登入後可能出現空白頁面或錯誤，這是正常現象，請保持分頁開啟。
login-instructions-step-3 = **3.** 從瀏覽器網址列複製完整網址。
login-instructions-step-4 = **4.** 選擇 **貼上網址** 並貼上複製的網址以完成連結。
login-security-notice = 請只貼上網址。切勿分享你的密碼或驗證碼。
login-source-notice = BotFragg 是開源專案：[BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) — 資料處理方式請見 [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md)。如果 BotFragg 對你有幫助，歡迎給儲存庫一顆星。
login-button = 登入 Riot
login-paste-button = 貼上網址
login-open-shop-button = 開啟我的商店
login-account-limit = 最多允許 { $max_accounts } 個帳號。
login-account-already-linked = 此 Riot 帳號已連結至其他 Discord 使用者。
login-code-missing = 我找不到登入碼。請從瀏覽器的網址列複製完整網址後再試一次。
login-attempt-expired = 此登入嘗試已過期。執行 `/登入` 再試一次。
login-code-rejected = Riot 拒絕了登入碼，可能已過期或已使用過。
login-nonce-mismatch = 登入回應與本次登入嘗試不符。
login-token-no-account = Riot 未回傳帳號識別碼。
login-account-details-unavailable = Riot 帳號詳細資料目前無法取得。
login-account-details-missing = 無法載入 Riot 帳號詳細資料。
login-failed = 登入失敗，請用 `/登入` 再試一次。
login-success = 你已登入 **{ $username }**。

logout-account-not-found = 我在你連結的帳號中找不到這個帳號。
logout-success = 已登出 **{ $username }**，你的通知與設定已保留。
deletedata-confirm-required = 將 **確認** 設為 **True** 以永久刪除你的資料。
deletedata-no-data = 沒有可刪除的 BotFragg 資料。操作指令日誌最多保留 { $days } 天。審核記錄（如有）將保留至營運者將其移除。
deletedata-success = 你的帳號資料已永久刪除。操作指令日誌最多保留 { $days } 天。審核記錄（如有）將保留至營運者將其移除。

battlepass-summary = **{ $act }** 將於 { $timestamp } 結束
battlepass-current-act = 目前幕次
battlepass-current-tier = 目前等級
battlepass-next-reward = 下一個獎勵
battlepass-completed = 戰鬥通行證完成！恭喜解鎖「休息一下」。
battlepass-unknown-reward = 未知獎勵
battlepass-radianite = 輻能
battlepass-reward-type-skin = 武器造型
battlepass-reward-type-buddy = 槍枝吊飾
battlepass-reward-type-player-card = 玩家卡面
battlepass-reward-type-spray = 噴漆
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = 貨幣
battlepass-reward-type-finished = 已完成
battlepass-reward-type-unknown = 未知
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = 你的任務
missions-empty = 你沒有使用中的任務。
missions-group-expires = { $kind } · 到期時間 { $timestamp }
mission-group-daily = 每日任務
mission-group-weekly = 每週任務
mission-group-other = 任務
missions-details-unavailable = 任務詳細資料無法取得
mission-default = 任務
missions-xp = { $xp } XP
missions-xp-unavailable = XP 無法取得
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = 進度無法取得

penalties-title = 配對懲罰
penalties-empty = 找不到 **{ $player }** 的懲罰。
penalties-account = 帳號：**{ $player }**
penalties-expires = **到期時間：** { $expiry }
penalties-games-remaining = **剩餘對局數：** { $games }
penalties-platform-scope = **適用平台：** { $scope }
penalties-all-platforms = 所有平台
penalties-effects = **影響：** { $effects }
penalties-warning = **警告：** { $warning }
penalties-warning-tier = 第 { $tier } 級警告
penalties-unknown-infraction = 未知違規
penalties-page-invalid = 此懲罰頁面無效。
penalties-effect-delayed-penalty = 延遲懲罰
penalties-effect-game-ban = 遊戲封鎖
penalties-effect-queue-delay = 配對延遲
penalties-effect-queue-restriction = 配對限制
penalties-effect-ranked-rating-penalty = 競技評分懲罰
penalties-effect-riot-restriction = Riot 限制
penalties-effect-riot-notification = Riot 通知
penalties-effect-xp-multiplier = XP 倍率
penalties-effect-premier-restriction = Premier 限制
penalties-effect-warning = 警告

settings-view-title = 你的設定
settings-view-description = 在下方選擇要變更的設定，就能開啟或關閉它。
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    選「是」開啟，選「否」關閉。
settings-updated = 已儲存！**{ $setting }** → **{ $value }**
settings-unknown-setting = 未知的設定。
setting-daily-shop = 每天透過私訊收到商店資訊
setting-hide-ign = 隱藏我的遊戲內名稱
setting-night-market-alerts = 想要的造型出現在夜市時通知我
setting-share-shop = 允許其他人用 /商店 查看我的商店

shop-user-not-sharing = 此使用者未註冊或未分享其商店。
shop-daily-header = **{ $username }** 的每日商店（{ $timestamp } 更新）
shop-night-market-header = **{ $username }** 的夜市（{ $timestamp } 結束）
shop-night-market-summary = 共節省：{ $currency } **{ $total }** · 最佳折扣：**{ $percent }%**
shop-accessory-header = **{ $username }** 的配件商店（{ $timestamp } 更新）
shop-night-market-button = 夜市
shop-featured-bundles-button = 精選組合包
shop-accessory-button = 配件商店
shop-skin-button = 造型商店
shop-account-select-placeholder = 切換帳號
shop-skin-select-placeholder = 選擇造型以查看其影片
shop-available-until = { $timestamp }結束販售
shop-price-unavailable = 價格無法取得
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = 精選組合包
shop-control-invalid = 此控制項無效。
shop-bundle-selection-invalid = 此組合包已無法取得。請重新執行 `/組合包`。
shop-featured-bundle-unavailable = 此組合包已無法取得。
shop-skin-selection-invalid = 此造型已無法取得。請重新執行 `/商店`。
shop-skin-unavailable = 此造型已無法取得。請重新執行 `/商店`。
shop-video-selection-invalid = 此影片已無法取得。請重新執行 `/商店`。
skin-video-unavailable = 此影片已無法取得。
skin-no-variants = 此造型沒有可用的等級或炫彩影片。
skin-variant-select-placeholder = 選擇等級或炫彩
skin-variant-prompt = 為 { $skin } 選擇等級或炫彩影片。
shop-account-selection-invalid = 此帳號選擇無效。
shop-night-market-none = **目前沒有開放的夜市。**
shop-accessory-all-owned = 目前沒有可用的配件。
skin-level = 等級
skin-chroma = 炫彩

bundles-currently-featured = 商店目前精選的組合包。
bundles-title = 精選組合包
bundles-none-featured = 目前沒有精選組合包。
bundles-select-placeholder = 選擇組合包
bundles-price = 組合包價格：{ $price }
bundles-omitted = { $count ->
   *[other] 另有 { $count } 個組合包未顯示。
}
bundles-unmatched-items = { $count ->
   *[other] 有 { $count } 個組合包內容物無法辨識。
}
bundles-hidden-items = { $count ->
   *[other] 另有 { $count } 個組合包內容物因 Discord 大小限制而未顯示。
}

balance-summary = 你的餘額
balance-vp = VP
balance-rp = 輻能點數
balance-kc = 王國幣

command-status-name = 狀態
command-status-description = 查看某個區域的 VALORANT 服務狀態
option-status-region-name = 區域
option-status-region-description = 要檢查的區域（預設為你帳號的區域）
status-title = VALORANT 狀態 — { $region }
status-all-clear = 目前沒有回報的異常事件或維護。
status-more = { $count ->
   *[other] 另有 { $count } 筆項目未顯示。
}

command-crosshair-name = 準星
command-crosshair-description = 查看並複製你的遊戲內準星
command-crosshair-view-name = 檢視
command-crosshair-view-description = 顯示你的準星設定檔、準星代碼與預覽
crosshair-title = 準星 — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = 選擇準星設定檔
crosshair-current-profile = 目前設定檔
crosshair-more-profiles = 另有 { $count } 個設定檔未顯示
crosshair-unavailable = 無法載入你的準星設定，請稍後再試。

crosshair-share-button = 分享
crosshair-refresh-button = 重新整理
crosshair-share-preview-description = 這正是將發布至此頻道的內容。
crosshair-share-post = 發布
crosshair-share-cancel = 取消
crosshair-share-success = 已分享準星。
crosshair-share-cancelled = 已取消分享。
crosshair-share-guild-only = 準星只能在伺服器頻道中分享。
crosshair-share-no-permission = BotFragg 無法在此頻道發布圖片。
crosshair-share-cooldown = { $seconds } 秒後就可以再次分享了。
crosshair-share-failed = 無法分享準星。

command-profile-name = 個人檔案
command-profile-description = 查看 VALORANT 個人檔案
profile-unranked = 未排名
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = 最高 { $rank }
profile-level = 等級 { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = 最近的競技對戰
profile-no-matches = 沒有最近的對戰
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = 競技

option-profile-user-name = 使用者
option-profile-user-description = 要查看其個人檔案的使用者
profile-user-not-sharing = 該使用者未分享其個人檔案。
profile-user-login-expired = 該使用者需要重新登入 Riot。
profile-user-not-registered = 該使用者尚未連結 Riot 帳號。
setting-share-profile = 允許其他人用 /個人檔案 查看我的個人檔案
profile-cooldown = { $seconds } 秒後就可以查看其他人的個人檔案了。

command-loadout-name = 裝備
command-loadout-description = 查看你裝備中的 VALORANT 造型
loadout-group-sidearms = 手槍
loadout-group-smgs-shotguns = 衝鋒槍與霰彈槍
loadout-group-rifles = 步槍
loadout-group-snipers-heavy = 狙擊槍與重型武器
loadout-group-melee = 近戰武器
loadout-group-other = 其他
loadout-empty = 未裝備主題造型
loadout-video-placeholder = 檢視已裝備的造型
loadout-video-selection-invalid = 這部影片已無法播放，請用 `/裝備` 選擇其他影片。

# top.gg vote
command-vote-name = 投票
command-vote-description = 在 top.gg 上為 BotFragg 投票
vote-description = 每 12 小時投票一次，幫助更多玩家發現 BotFragg。
vote-not-configured = 此機器人未設定投票。
join-vote = 在 top.gg 上為 BotFragg 投票，幫助更多玩家發現它。
moderation-unbanned = 你已不再被禁止使用 BotFragg。
moderation-banned = 你已被禁止使用 BotFragg。如果你認為這是錯誤，請聯絡機器人擁有者。
