error-command-quota = 你连续用了太多次命令，请{ $timestamp }再试。
error-command-failed = 我没能完成这次请求，请再试一次。
error-unexpected-failure = { error-command-failed }

    _开发者说：“在我电脑上明明能跑啊。”真羡慕那台电脑。_
error-bot-starting = 我还在启动，稍等一下再试吧。
error-not-registered = 请先用 `/登录` 关联你的 Riot 账号。
error-account-unavailable = 此账号已不可用。
error-riot-auth-temporarily-unavailable = Riot 身份验证当前不可用，请稍后再试。
error-riot-login-expired = 你的 Riot 登录已过期，请用 `/登录` 重新登录。
error-riot-services-unavailable = Riot 服务当前不可用，请稍后再试。

    _Riot 会给自家服务器发挂机处罚吗？_

common-direct-message = 私信
common-next = 下一页
common-no = 否
common-none-listed = 未列出
common-not-specified = 未指定
common-page-of = 第 { $page } 页，共 { $pages } 页
common-previous = 上一页
common-type = 类型
common-unavailable = 不可用
common-unknown = 未知
common-xp = XP
common-yes = 是

account-already-selected = **{ $username }** 已是你的当前账号。
account-no-username = [无用户名]
account-not-found = 我在你关联的账号里没找到这个账号。
account-switched = 已切换到 **{ $number }. { $username }**。
accounts-entry = { $number }. { $username }
accounts-none-left = 你没有已关联的账号。
accounts-page = 第 { $page }/{ $pages } 页
accounts-page-invalid = 页码无效。
accounts-title = 你已关联的账号

component-button-other-owner = 此按钮属于其他用户。请自行执行该命令。
component-button-unavailable = 此按钮已不可用。
component-select-other-owner = 此菜单属于其他用户。
component-select-unavailable = 此菜单已不可用。

command-account-name = 账号
command-account-description = 切换当前 VALORANT 账号
command-accounts-name = 账号列表
command-accounts-description = 查看已关联的 VALORANT 账号
command-alert-name = 提醒
command-alert-description = 当你的商店出现指定皮肤时通过私信通知你
command-alerts-name = 提醒管理
command-alerts-description = 查看和管理你的皮肤提醒
command-balance-name = 余额
command-balance-description = 查看你的 VP、辐能点数和王国币
command-battlepass-name = 战斗通行证
command-battlepass-description = 查看你的战斗通行证进度
command-botinfo-name = 机器人信息
command-botinfo-description = 查看关于 BotFragg 的信息
command-bundles-name = 套装
command-bundles-description = 查看商店当前上架的套装
command-deletedata-name = 删除数据
command-deletedata-description = 永久删除你的 BotFragg 数据
command-donate-description = 支持 BotFragg 的开发
command-help-name = 帮助
command-help-description = 查看可用的 BotFragg 命令
command-links-name = 链接
command-links-description = 查看 BotFragg 官方链接
command-login-name = 登录
command-login-description = 关联你的 Riot 账号
command-logout-name = 登出
command-logout-description = 退出登录并保留提醒和设置
command-missions-name = 任务
command-missions-description = 查看你的每日和每周任务
command-nightmarket-name = 夜市
command-nightmarket-description = 查看你的夜市（开放时）
command-penalties-name = 处罚
command-penalties-description = 查看你的匹配处罚
command-ping-name = 延迟
command-ping-description = 查看 BotFragg 当前延迟
command-settings-name = 设置
command-settings-description = 查看或修改你的设置
command-settings-set-name = 修改
command-settings-set-description = 修改一项设置
command-settings-view-name = 查看
command-settings-view-description = 查看你的当前设置
command-shop-name = 商店
command-shop-description = 查看你的每日商店
command-testalerts-name = 测试提醒
command-testalerts-description = 验证提醒私信能否正常送达

option-account-account-name = 账号
option-alert-account-name = 账号
option-alert-account-description = 选择一个或所有账号。留空则使用已保存的设置。
option-account-account-description = 要切换到的已关联 VALORANT 账号
option-alert-skin-name = 皮肤
option-alert-skin-description = 要接收提醒的皮肤
option-logout-account-name = 账号
option-logout-account-description = 要退出登录的已关联 VALORANT 账号
option-deletedata-confirm-name = 确认
option-deletedata-confirm-description = 确认永久删除你的数据
option-settings-set-setting-name = 设置项
option-settings-set-setting-description = 要修改的设置项
option-shop-user-name = 用户
option-shop-user-description = 要查看其共享商店的用户

ping-title = 🏓 乒乓
ping-websocket-latency = WebSocket 延迟
ping-database-latency = 数据库延迟

botinfo-title = 关于 { $name }
botinfo-description = BotFragg 是一款 VALORANT 助手，可用于查看商店、余额、战斗通行证进度和提醒。
botinfo-recent-commits = 最近的提交
botinfo-commits-unavailable = 提交历史当前不可用。
botinfo-no-commits = 未找到提交。
botinfo-commit = 提交
botinfo-commit-date = { $timestamp }
botinfo-community = 社区
botinfo-servers = **服务器：** { $count }
botinfo-registered-users = **注册用户：** { $count }
botinfo-members = **成员：** { $count }
botinfo-channels = **频道：** { $count }
botinfo-commands = **命令：** { $count }
botinfo-software = 软件
botinfo-source-lines = **源代码行数：** { $count }
botinfo-python = **Python：** { $version }
botinfo-discord-py = **discord.py：** { $version }
botinfo-process = 进程
botinfo-os = **操作系统：** { $name }
botinfo-bot-uptime = **机器人运行时间：** { $timestamp }
botinfo-system-uptime = **系统运行时间：** { $timestamp }
botinfo-process-cpu = **进程 CPU：** { $value }{ $unit }
botinfo-memory = **内存：** { $value }{ $unit }

help-title = BotFragg 帮助
help-intro = 所有命令均可作为斜杠命令使用（`/`）。
help-command-entry = { $command } — { $description }
help-category-commands = { $category } 命令
help-category-misc = 其他
help-category-valorant = VALORANT
links-title = 🔗 链接
links-description = 使用下方按钮访问 BotFragg 资源。
donate-title = 💜 支持 BotFragg
donate-description = BotFragg 免费且开源。如果你想支持开发，可以在下方选择赞助方式。

link-invite = 邀请 BotFragg
link-support = 支持服务器
link-vote = 为 BotFragg 投票
link-website = 网站
link-github = GitHub 仓库

staff-owner-only = 此命令仅限机器人所有者使用。

dev-maintenance-title = 正在维护
dev-maintenance-description = 我正在维护中，请稍后再试。
dev-maintenance-reason = 维护原因
dev-announcement-title = 来自 BotFragg 的消息
dev-announcement-read-button = 标为已读
dev-announcement-read = 这条消息已标为已读。

alert-already-exists = 你已经为 **{ $skin }** 设置了提醒。
alert-created = **{ $skin }** 上架时，我会提醒你。
alert-control-invalid = 此提醒控件无效。
alert-no-longer-exists = 此提醒已不存在。
alert-page-invalid = 此提醒页码无效。
alert-removed = 我已取消以下账号的 **{ $skin }** 提醒。
alert-that-skin = 此皮肤
alert-unknown-skin = 未知皮肤
alert-skin-not-found = 我没找到这款皮肤，试试从推荐列表里选一款吧。
alert-skin-no-longer-in-catalog = 此皮肤已不再可用。
alert-test-message = 测试提醒 · **{ $username }** · **{ $skin }**
    商店将在 { $timestamp } 刷新
alerts-empty = 你当前没有生效中的提醒。
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = 所有账号
setting-alert-all-accounts = 默认给所有已关联账号设置新皮肤提醒
settings-toggle-placeholder = 想更改哪项设置？
daily-shop-disable-button = 关闭每日商店私信
daily-shop-disabled = 我不会再给你发每日商店私信了。皮肤提醒设置保持不变。
alerts-title = 你的提醒
alerts-remove-button = 移除提醒
alerts-credentials-expired = 以下账号的 Riot 登录已过期。请分别重新登录，我就能继续查看商店并给你发提醒了。
test-alerts-dm-failed = 我没法给你发私信。请检查 Discord 的隐私设置后再试。
test-alerts-sent = 我发了一条测试消息，去看看你的私信吧！
test-alerts-generic-message = 测试提醒已送达！看来我在私信里还挺准的。

alert-notification = **{ $username }** 的每日商店刷出了 **{ $skin }**！商店将在 { $timestamp } 刷新。

alert-notification-night-market = **{ $username }** 的夜市刷出了 **{ $skin }**！优惠将在 { $timestamp } 结束。

login-modal-title = 完成 Riot 登录
login-modal-label = 登录链接
login-modal-placeholder = 粘贴浏览器中的链接
login-instructions-title = 登录 Riot
login-instructions = 关联你的 Riot 账号，即可查看商店、余额、战斗通行证进度和提醒。
login-instructions-step-1 = **1.** 选择 **登录 Riot**，然后在 Riot 网站上登录。
login-instructions-step-2 = **2.** 登录后可能会出现空白页面或错误，这是正常现象。请保持标签页打开。
login-instructions-step-3 = **3.** 从浏览器地址栏复制完整链接。
login-instructions-step-4 = **4.** 选择 **粘贴链接**，粘贴复制的链接以完成关联。
login-security-notice = 只需粘贴链接。切勿分享你的密码或验证码。
login-source-notice = BotFragg 是开源项目：[BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) — 数据处理方式请参阅 [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md)。如果 BotFragg 对你有帮助，欢迎为仓库加星。
login-button = 登录 Riot
login-paste-button = 粘贴链接
login-open-shop-button = 打开我的商店
login-account-limit = 最多允许关联 { $max_accounts } 个账号。
login-account-already-linked = 此 Riot 账号已关联到另一位 Discord 用户。
login-code-missing = 我没找到登录码。请从浏览器地址栏复制完整的网址再试。
login-attempt-expired = 此登录尝试已过期。请运行 `/登录` 重试。
login-code-rejected = Riot 拒绝了该登录代码，它可能已过期或已被使用。
login-nonce-mismatch = 登录响应与此登录尝试不匹配。
login-token-no-account = Riot 未返回账号标识符。
login-account-details-unavailable = Riot 账号详情当前不可用。
login-account-details-missing = 无法加载 Riot 账号详情。
login-failed = 登录失败了，请用 `/登录` 再试一次。
login-success = 你已登录 **{ $username }**。

logout-account-not-found = 我在你关联的账号里没找到这个账号。
logout-success = 已登出 **{ $username }**。你的提醒和设置已保留。
deletedata-confirm-required = 如需永久删除数据，请将 **确认** 设为 **True**。
deletedata-no-data = 没有可删除的 BotFragg 数据。操作命令日志最多保留 { $days } 天。审核记录（如有）将保留至运营者将其移除。
deletedata-success = 你的账号数据已被永久删除。操作命令日志最多保留 { $days } 天。审核记录（如有）将保留至运营者将其移除。

battlepass-summary = **{ $act }** 将于 { $timestamp } 结束
battlepass-current-act = 当前幕
battlepass-current-tier = 当前等级
battlepass-next-reward = 下一奖励
battlepass-completed = 战斗通行证已完成！恭喜解锁「休息一下」。
battlepass-unknown-reward = 未知奖励
battlepass-radianite = 辐能
battlepass-reward-type-skin = 武器皮肤
battlepass-reward-type-buddy = 枪械挂饰
battlepass-reward-type-player-card = 玩家卡面
battlepass-reward-type-spray = 喷漆
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = 货币
battlepass-reward-type-finished = 已完成
battlepass-reward-type-unknown = 未知
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = 你的任务
missions-empty = 你没有进行中的任务。
missions-group-expires = { $kind } · 将于 { $timestamp } 到期
mission-group-daily = 每日任务
mission-group-weekly = 每周任务
mission-group-other = 任务
missions-details-unavailable = 任务详情不可用
mission-default = 任务
missions-xp = { $xp } XP
missions-xp-unavailable = XP 不可用
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = 进度不可用

penalties-title = 匹配处罚
penalties-empty = 未发现 **{ $player }** 的处罚。
penalties-account = 账号：**{ $player }**
penalties-expires = **到期时间：** { $expiry }
penalties-games-remaining = **剩余场次：** { $games }
penalties-platform-scope = **适用范围：** { $scope }
penalties-all-platforms = 所有平台
penalties-effects = **效果：** { $effects }
penalties-warning = **警告：** { $warning }
penalties-warning-tier = 等级 { $tier }
penalties-unknown-infraction = 未知违规
penalties-page-invalid = 此处罚页码无效。
penalties-effect-delayed-penalty = 延迟处罚
penalties-effect-game-ban = 游戏封禁
penalties-effect-queue-delay = 匹配延迟
penalties-effect-queue-restriction = 匹配限制
penalties-effect-ranked-rating-penalty = 排位评分处罚
penalties-effect-riot-restriction = Riot 限制
penalties-effect-riot-notification = Riot 通知
penalties-effect-xp-multiplier = XP 倍率
penalties-effect-premier-restriction = Premier 限制
penalties-effect-warning = 警告

settings-view-title = 你的设置
settings-view-description = 在下方选择一项设置，就能开启或关闭它。
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    选择“是”开启，选择“否”关闭。
settings-updated = 已保存！**{ $setting }** → **{ $value }**
settings-unknown-setting = 未知设置项。
setting-daily-shop = 每天私信通知我商店上新
setting-hide-ign = 隐藏我的游戏内名称
setting-night-market-alerts = 关注的皮肤出现在夜市时提醒我
setting-share-shop = 允许其他人用 /商店 查看我的商店

shop-user-not-sharing = 该用户尚未注册，或尚未共享其商店。
shop-daily-header = **{ $username }** 的每日商店（刷新时间 { $timestamp }）
shop-night-market-header = **{ $username }** 的夜市（结束时间 { $timestamp }）
shop-night-market-summary = 共节省：{ $currency } **{ $total }** · 最佳折扣：**{ $percent }%**
shop-accessory-header = **{ $username }** 的配件商店（刷新时间 { $timestamp }）
shop-night-market-button = 夜市
shop-featured-bundles-button = 精选套装
shop-accessory-button = 配件商店
shop-skin-button = 皮肤商店
shop-account-select-placeholder = 切换账号
shop-skin-select-placeholder = 选择皮肤以查看其视频
shop-available-until = { $timestamp }结束售卖
shop-price-unavailable = 价格不可用
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~（-{ $percent }%）
shop-item-quantity = { $name } ×{ $count }
shop-featured-bundle = 精选套装
shop-control-invalid = 此控件无效。
shop-bundle-selection-invalid = 此套装已不可用。请重新运行 `/套装`。
shop-featured-bundle-unavailable = 此套装已不可用。
shop-skin-selection-invalid = 此皮肤已不可用。请重新运行 `/商店`。
shop-skin-unavailable = 此皮肤已不可用。请重新运行 `/商店`。
shop-video-selection-invalid = 此视频已不可用。请重新运行 `/商店`。
skin-video-unavailable = 此视频已不可用。
skin-no-variants = 此皮肤没有可用的等级或炫彩视频。
skin-variant-select-placeholder = 选择等级或炫彩
skin-variant-prompt = 为 { $skin } 选择一个等级或炫彩视频。
shop-account-selection-invalid = 此账号选择无效。
shop-night-market-none = **当前没有开放的夜市。**
shop-accessory-all-owned = 目前没有可用的配件。
skin-level = 等级
skin-chroma = 炫彩

bundles-currently-featured = 当前在商店中上架的套装。
bundles-title = 精选套装
bundles-none-featured = 当前没有精选套装上架。
bundles-select-placeholder = 选择套装
bundles-price = 套装价格：{ $price }
bundles-omitted = { $count ->
   *[other] 另有 { $count } 个套装未显示。
}
bundles-unmatched-items = { $count ->
   *[other] 有 { $count } 个套装物品无法识别。
}
bundles-hidden-items = { $count ->
   *[other] 由于 Discord 的大小限制，另有 { $count } 个套装物品未显示。
}

balance-summary = 你的余额
balance-vp = VP
balance-rp = 辐能点数
balance-kc = 王国币

command-status-name = 状态
command-status-description = 查看某地区的 VALORANT 服务状态
option-status-region-name = 地区
option-status-region-description = 要检查的地区（默认为你账号所在的地区）
status-title = VALORANT 服务状态 — { $region }
status-all-clear = 当前没有生效中的故障或维护。
status-more = { $count ->
   *[other] 另有 { $count } 条记录未显示。
}

command-crosshair-name = 准星
command-crosshair-description = 查看并复制你的游戏内准星
command-crosshair-view-name = 查看
command-crosshair-view-description = 显示你的准星配置、导出代码和预览
crosshair-title = 准星 — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = 选择准星配置
crosshair-current-profile = 当前配置
crosshair-more-profiles = 另有 { $count } 个配置未显示
crosshair-unavailable = 无法加载你的准星设置。请稍后再试。

crosshair-share-button = 分享
crosshair-refresh-button = 刷新
crosshair-share-preview-description = 这将原样发布在此频道。
crosshair-share-post = 发布
crosshair-share-cancel = 取消
crosshair-share-success = 准星已分享。
crosshair-share-cancelled = 已取消分享。
crosshair-share-guild-only = 准星只能在服务器频道中分享。
crosshair-share-no-permission = BotFragg 无法在此频道发布图片。
crosshair-share-cooldown = { $seconds } 秒后就可以再次分享了。
crosshair-share-failed = 无法分享准星。

command-profile-name = 个人资料
command-profile-description = 查看 VALORANT 个人资料
profile-unranked = 未定级
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = 最高段位 { $rank }
profile-level = 等级 { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = 最近的竞技对局
profile-no-matches = 没有最近对局
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = 竞技模式

option-profile-user-name = 用户
option-profile-user-description = 要查看其个人资料的用户
profile-user-not-sharing = 该用户未共享其个人资料。
profile-user-login-expired = 该用户需要重新登录 Riot。
profile-user-not-registered = 该用户尚未关联 Riot 账号。
setting-share-profile = 允许其他人用 /个人资料 查看我的个人资料
profile-cooldown = { $seconds } 秒后就可以查看其他人的资料了。

command-loadout-name = 配装
command-loadout-description = 查看你已装备的 VALORANT 皮肤
loadout-group-sidearms = 随身武器
loadout-group-smgs-shotguns = 冲锋枪与霰弹枪
loadout-group-rifles = 步枪
loadout-group-snipers-heavy = 狙击枪与重型武器
loadout-group-melee = 近战武器
loadout-group-other = 其他
loadout-empty = 未装备主题皮肤
loadout-video-placeholder = 检视已装备的皮肤
loadout-video-selection-invalid = 这个视频已无法播放，请用 `/配装` 选择其他视频。

# top.gg vote
command-vote-name = 投票
command-vote-description = 在 top.gg 上为 BotFragg 投票
vote-description = 每 12 小时投票一次，帮助更多玩家发现 BotFragg。
vote-not-configured = 此机器人未配置投票。
join-vote = 在 top.gg 上为 BotFragg 投票，帮助更多玩家发现它。
moderation-unbanned = 你已不再被禁止使用 BotFragg。
moderation-banned = 你已被禁止使用 BotFragg。如果你认为这是一个错误，请联系机器人所有者。
