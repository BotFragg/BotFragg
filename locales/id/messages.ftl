error-command-quota = Terlalu banyak perintah sekaligus. Coba lagi { $timestamp }.
error-command-failed = Saya belum bisa memproses permintaan Anda. Silakan coba lagi.
error-unexpected-failure = { error-command-failed }

    _Kata developer saya, di komputernya lancar. Enak sekali jadi komputernya._
error-bot-starting = Saya masih bersiap. Coba lagi sebentar lagi.
error-not-registered = Hubungkan akun Riot Anda terlebih dahulu dengan `/masuk`.
error-account-unavailable = Akun ini sudah tidak tersedia.
error-riot-auth-temporarily-unavailable = Autentikasi Riot sedang tidak tersedia. Silakan coba lagi nanti.
error-riot-login-expired = Sesi Riot Anda sudah berakhir. Masuk lagi dengan `/masuk`.
error-riot-services-unavailable = Layanan Riot sedang tidak tersedia. Silakan coba lagi nanti.

    _Kalau server Riot AFK, kena penalti juga, nggak?_

common-direct-message = Pesan langsung
common-next = Berikutnya
common-no = Tidak
common-none-listed = Tidak ada item yang tercantum
common-not-specified = Tidak ditentukan
common-page-of = Halaman { $page } dari { $pages }
common-previous = Sebelumnya
common-type = Jenis
common-unavailable = Tidak tersedia
common-unknown = Tidak diketahui
common-xp = XP
common-yes = Ya

account-already-selected = **{ $username }** sudah menjadi akun aktif Anda.
account-no-username = [Tanpa nama pengguna]
account-not-found = Saya tidak menemukan akun itu di daftar akun yang terhubung.
account-switched = Sekarang Anda menggunakan akun **{ $number }. { $username }**.
accounts-entry = { $number }. { $username }
accounts-none-left = Anda tidak memiliki akun tertaut.
accounts-page = Halaman { $page }/{ $pages }
accounts-page-invalid = Halaman ini tidak valid.
accounts-title = Akun tertaut Anda

component-button-other-owner = Tombol ini milik pengguna lain. Jalankan perintahnya sendiri.
component-button-unavailable = Tombol ini sudah tidak tersedia.
component-select-other-owner = Menu ini milik pengguna lain.
component-select-unavailable = Menu ini sudah tidak tersedia.

command-account-name = akun
command-account-description = Ganti akun VALORANT aktif Anda
command-accounts-name = akun-tertaut
command-accounts-description = Lihat akun VALORANT yang Anda tautkan
command-alert-name = buat-notifikasi
command-alert-description = Terima pesan langsung saat skin muncul di toko Anda
command-alerts-name = notifikasi
command-alerts-description = Lihat dan kelola notifikasi skin Anda
command-balance-name = saldo
command-balance-description = Lihat saldo VP, Radianite, dan Kingdom Credits Anda
command-battlepass-name = battlepass
command-battlepass-description = Lihat progres Battlepass Anda
command-botinfo-name = tentang
command-botinfo-description = Lihat informasi tentang BotFragg
command-bundles-name = paket
command-bundles-description = Lihat paket yang sedang ditampilkan di toko
command-deletedata-name = hapus-data
command-deletedata-description = Hapus data BotFragg Anda secara permanen
command-donate-description = Dukung pengembangan BotFragg
command-help-name = bantuan
command-help-description = Lihat perintah BotFragg yang tersedia
command-links-name = tautan
command-links-description = Lihat tautan resmi BotFragg
command-login-name = masuk
command-login-description = Hubungkan akun Riot Anda
command-logout-name = keluar
command-logout-description = Keluar dari akun Riot tanpa menghapus notifikasi dan pengaturan
command-missions-name = misi
command-missions-description = Lihat misi harian dan mingguan Anda
command-nightmarket-name = pasar-malam
command-nightmarket-description = Lihat Pasar Malam Anda jika tersedia
command-penalties-name = penalti
command-penalties-description = Lihat penalti matchmaking Anda
command-ping-name = ping
command-ping-description = Lihat latensi BotFragg saat ini
command-settings-name = pengaturan
command-settings-description = Lihat atau ubah pengaturan Anda
command-settings-set-name = atur
command-settings-set-description = Ubah sebuah pengaturan
command-settings-view-name = lihat
command-settings-view-description = Lihat pengaturan Anda saat ini
command-shop-name = toko
command-shop-description = Lihat toko harian Anda
command-testalerts-name = uji-notifikasi
command-testalerts-description = Periksa apakah pesan langsung notifikasi dapat dikirim

option-account-account-name = akun
option-alert-account-name = akun
option-alert-account-description = Pilih satu atau semua akun. Kosongkan untuk memakai pengaturan Anda.
option-account-account-description = Akun VALORANT tertaut yang ingin Anda jadikan akun aktif
option-alert-skin-name = skin
option-alert-skin-description = Skin yang ingin Anda dapatkan notifikasinya
option-logout-account-name = akun
option-logout-account-description = Akun VALORANT tertaut yang ingin Anda putuskan tautannya
option-deletedata-confirm-name = konfirmasi
option-deletedata-confirm-description = Konfirmasikan penghapusan permanen data Anda
option-settings-set-setting-name = pengaturan
option-settings-set-setting-description = Pengaturan yang ingin Anda ubah
option-shop-user-name = pengguna
option-shop-user-description = Pengguna yang tokonya telah dibagikan dan ingin Anda lihat

ping-title = 🏓 Pong
ping-websocket-latency = Latensi WebSocket
ping-database-latency = Latensi basis data

botinfo-title = Tentang { $name }
botinfo-description = BotFragg adalah bot pendamping VALORANT untuk melihat toko, saldo, progres Battlepass, dan notifikasi Anda.
botinfo-recent-commits = Commit terbaru
botinfo-commits-unavailable = Riwayat commit sedang tidak tersedia.
botinfo-no-commits = Tidak ada commit yang ditemukan.
botinfo-commit = Commit
botinfo-commit-date = { $timestamp }
botinfo-community = Komunitas
botinfo-servers = **Server:** { $count }
botinfo-registered-users = **Pengguna terdaftar:** { $count }
botinfo-members = **Anggota:** { $count }
botinfo-channels = **Kanal:** { $count }
botinfo-commands = **Perintah:** { $count }
botinfo-software = Perangkat lunak
botinfo-source-lines = **Baris kode:** { $count }
botinfo-python = **Python:** { $version }
botinfo-discord-py = **discord.py:** { $version }
botinfo-process = Proses
botinfo-os = **Sistem operasi:** { $name }
botinfo-bot-uptime = **Waktu aktif bot:** { $timestamp }
botinfo-system-uptime = **Waktu aktif sistem:** { $timestamp }
botinfo-process-cpu = **CPU proses:** { $value }{ $unit }
botinfo-memory = **Memori:** { $value }{ $unit }

help-title = Bantuan BotFragg
help-intro = Semua perintah dapat digunakan sebagai slash command (`/`).
help-command-entry = { $command } — { $description }
help-category-commands = Perintah { $category }
help-category-misc = Lain-lain
help-category-valorant = VALORANT
links-title = 🔗 Tautan
links-description = Gunakan tombol di bawah untuk membuka sumber daya BotFragg.
donate-title = 💜 Dukung BotFragg
donate-description = BotFragg gratis dan bersumber terbuka. Kalau ingin membantu pengembangannya, pilih salah satu cara di bawah ini.

link-invite = Undang BotFragg
link-support = Server bantuan
link-vote = Beri suara untuk BotFragg
link-website = Situs web
link-github = Repositori GitHub

staff-owner-only = Perintah ini hanya dapat digunakan oleh pemilik bot.

dev-maintenance-title = Sedang dalam pemeliharaan
dev-maintenance-description = BotFragg sedang dalam pemeliharaan. Silakan coba lagi nanti.
dev-maintenance-reason = Alasan
dev-announcement-title = Kabar dari BotFragg
dev-announcement-read-button = Tandai sudah dibaca
dev-announcement-read = Pesan ini sudah kutandai sebagai dibaca.

alert-already-exists = Anda sudah memasang notifikasi untuk **{ $skin }**.
alert-created = Saya akan memberi tahu Anda saat **{ $skin }** muncul.
alert-control-invalid = Kontrol notifikasi ini tidak valid.
alert-no-longer-exists = Notifikasi ini sudah tidak ada.
alert-page-invalid = Halaman notifikasi ini tidak valid.
alert-removed = Saya sudah menghapus notifikasi **{ $skin }** untuk akun di bawah ini.
alert-that-skin = skin ini
alert-unknown-skin = Skin tidak diketahui
alert-skin-not-found = Saya tidak menemukan skin itu. Coba pilih dari daftar saran.
alert-skin-no-longer-in-catalog = Skin ini sudah tidak tersedia.
alert-test-message = Notifikasi percobaan · **{ $username }** · **{ $skin }**
    Isi toko berubah { $timestamp }
alerts-empty = Anda tidak memiliki notifikasi aktif.
alerts-list-entry = **{ $number }.** **{ $name }** · { $username }
alert-all-accounts = Semua akun
setting-alert-all-accounts = Pasang notifikasi baru untuk semua akun tertaut secara default
settings-toggle-placeholder = Apa yang ingin Anda ubah?
daily-shop-disable-button = Nonaktifkan DM toko harian
daily-shop-disabled = Saya tidak akan mengirim penawaran harian lewat DM lagi. Notifikasi skin Anda tetap sama.
alerts-title = Notifikasi Anda
alerts-remove-button = Hapus notifikasi
alerts-credentials-expired = Sesi Riot untuk akun di bawah ini sudah berakhir. Masuk lagi ke setiap akun agar saya bisa memeriksa toko dan mengirim notifikasi lagi.
test-alerts-dm-failed = Saya tidak bisa mengirim DM. Periksa pengaturan privasi Discord Anda dan coba lagi.
test-alerts-sent = Saya sudah mengirim pesan percobaan. Periksa DM Anda!
test-alerts-generic-message = Pesan percobaan sampai! Ternyata bidikan saya lebih akurat lewat DM.

alert-notification = **{ $skin }** muncul di toko harian **{ $username }**! Isi toko berubah { $timestamp }.

alert-notification-night-market = **{ $skin }** muncul di Pasar Malam **{ $username }**! Penawaran berakhir { $timestamp }.

login-modal-title = Selesaikan login Riot
login-modal-label = URL login
login-modal-placeholder = Tempel URL dari browser Anda
login-instructions-title = Masuk ke Riot
login-instructions = Hubungkan akun Riot Anda untuk melihat toko, saldo, progres Battlepass, dan notifikasi.
login-instructions-step-1 = **1.** Pilih **Masuk ke Riot**, lalu login di situs Riot.
login-instructions-step-2 = **2.** Setelah masuk, halaman kosong atau pesan kesalahan mungkin muncul. Ini wajar. Biarkan tab tetap terbuka.
login-instructions-step-3 = **3.** Salin URL lengkap dari bilah alamat browser.
login-instructions-step-4 = **4.** Pilih **Tempel URL**, lalu tempel URL yang disalin untuk menyelesaikan koneksi.
login-security-notice = Tempel URL saja. Jangan pernah membagikan kata sandi atau kode verifikasi Anda.
login-source-notice = BotFragg adalah sumber terbuka: [BotFragg/BotFragg](https://github.com/BotFragg/BotFragg) - lihat [PRIVACY.md](https://github.com/BotFragg/BotFragg/blob/main/PRIVACY.md) untuk cara data Anda ditangani. Jika BotFragg bermanfaat, pertimbangkan memberi bintang pada repositori.
login-button = Masuk ke Riot
login-paste-button = Tempel URL
login-open-shop-button = Buka toko saya
login-account-limit = Anda hanya dapat menautkan maksimal { $max_accounts } akun.
login-account-already-linked = Akun Riot ini sudah ditautkan ke pengguna Discord lain.
login-code-missing = Saya tidak menemukan kode masuk. Salin URL lengkap dari bilah alamat browser dan coba lagi.
login-attempt-expired = Upaya login ini sudah kedaluwarsa. Jalankan `/masuk` untuk mencoba lagi.
login-code-rejected = Riot menolak kode login. Kode tersebut mungkin sudah kedaluwarsa atau pernah digunakan.
login-nonce-mismatch = Respons login tidak cocok dengan upaya login ini.
login-token-no-account = Riot tidak mengirimkan ID akun.
login-account-details-unavailable = Detail akun Riot sedang tidak tersedia.
login-account-details-missing = Detail akun Riot tidak dapat dimuat.
login-failed = Proses masuk gagal. Coba lagi dengan `/masuk`.
login-success = Anda sudah masuk sebagai **{ $username }**.

logout-account-not-found = Saya tidak menemukan akun itu di daftar akun yang terhubung.
logout-success = Anda keluar dari akun **{ $username }**. Notifikasi dan pengaturan Anda tetap tersimpan.
deletedata-confirm-required = Atur **konfirmasi** ke **Ya** untuk menghapus data Anda secara permanen.
deletedata-no-data = Tidak ada data BotFragg yang perlu dihapus. Log operasional perintah disimpan hingga { $days } hari. Catatan moderasi, jika ada, disimpan hingga operator menghapusnya.
deletedata-success = Data akun Anda telah dihapus secara permanen. Log operasional perintah disimpan hingga { $days } hari. Catatan moderasi, jika ada, disimpan hingga operator menghapusnya.

battlepass-summary = **{ $act }** berakhir pada { $timestamp }
battlepass-current-act = Act saat ini
battlepass-current-tier = Tier saat ini
battlepass-next-reward = Hadiah berikutnya
battlepass-completed = Battlepass selesai! Hadiah berikutnya? Istirahat sejenak. Anda pantas mendapatkannya.
battlepass-unknown-reward = Hadiah tidak diketahui
battlepass-radianite = Radianite
battlepass-reward-type-skin = Skin senjata
battlepass-reward-type-buddy = Gun buddy
battlepass-reward-type-player-card = Kartu pemain
battlepass-reward-type-spray = Spray
battlepass-reward-type-flex = Flex
battlepass-reward-type-currency = Mata uang
battlepass-reward-type-finished = Selesai
battlepass-reward-type-unknown = Tidak diketahui
battlepass-xp-progress = `{ $progress }/{ $target }` { $bar }
missions-title = Misi Anda
missions-empty = Anda tidak memiliki misi aktif.
missions-group-expires = { $kind } · Berakhir pada { $timestamp }
mission-group-daily = Misi harian
mission-group-weekly = Misi mingguan
mission-group-other = Misi
missions-details-unavailable = Detail misi tidak tersedia
mission-default = Misi
missions-xp = { $xp } XP
missions-xp-unavailable = XP tidak tersedia
missions-title-reward = **{ $title } · { $reward }**
missions-progress = { $bar } `{ $progress }/{ $target }`
missions-progress-unavailable = Progres tidak tersedia

penalties-title = Penalti matchmaking
penalties-empty = Tidak ada penalti yang ditemukan untuk **{ $player }**.
penalties-account = Akun: **{ $player }**
penalties-expires = **Berakhir:** { $expiry }
penalties-games-remaining = **Sisa pertandingan:** { $games }
penalties-platform-scope = **Berlaku untuk:** { $scope }
penalties-all-platforms = Semua platform
penalties-effects = **Efek:** { $effects }
penalties-warning = **Peringatan:** { $warning }
penalties-warning-tier = Tingkat { $tier }
penalties-unknown-infraction = Pelanggaran tidak diketahui
penalties-page-invalid = Halaman penalti ini tidak valid.
penalties-effect-delayed-penalty = Penalti tertunda
penalties-effect-game-ban = Ban dalam game
penalties-effect-queue-delay = Penundaan antrean
penalties-effect-queue-restriction = Pembatasan antrean
penalties-effect-ranked-rating-penalty = Penalti RR Ranked
penalties-effect-riot-restriction = Pembatasan Riot
penalties-effect-riot-notification = Notifikasi Riot
penalties-effect-xp-multiplier = Pengali XP
penalties-effect-premier-restriction = Pembatasan Premier
penalties-effect-warning = Peringatan

settings-view-title = Pengaturan Anda
settings-view-description = Pilih pengaturan di bawah untuk mengaktifkan atau menonaktifkannya.
settings-set-placeholder = { $setting }
settings-set-prompt = **{ $setting }**
    Pilih Ya untuk mengaktifkan atau Tidak untuk menonaktifkan.
settings-updated = Tersimpan! **{ $setting }** → **{ $value }**
settings-unknown-setting = Pengaturan tidak dikenal.
setting-daily-shop = Kirim penawaran toko harian lewat DM
setting-hide-ign = Sembunyikan nama saya di dalam game
setting-night-market-alerts = Beri tahu saya saat skin dalam daftar saya muncul di Pasar Malam
setting-share-shop = Izinkan orang lain melihat toko saya lewat /toko

shop-user-not-sharing = Pengguna ini belum terdaftar atau belum membagikan tokonya.
shop-daily-header = Toko harian **{ $username }** (diperbarui pada { $timestamp })
shop-night-market-header = Pasar Malam **{ $username }** (berakhir pada { $timestamp })
shop-night-market-summary = Total hemat: { $currency } **{ $total }** · Diskon terbaik: **{ $percent }%**
shop-accessory-header = Toko aksesori **{ $username }** (diperbarui pada { $timestamp })
shop-night-market-button = Pasar Malam
shop-featured-bundles-button = Paket unggulan
shop-accessory-button = Toko aksesori
shop-skin-button = Toko skin
shop-account-select-placeholder = Ganti akun
shop-skin-select-placeholder = Pilih skin untuk melihat videonya
shop-available-until = Penawaran berakhir { $timestamp }
shop-price-unavailable = Harga tidak tersedia
shop-price = { $currency } **{ $price }**
shop-price-discount = { $currency } **{ $price }** ~~{ $original }~~ (-{ $percent }%)
shop-item-quantity = { $name } x{ $count }
shop-featured-bundle = Paket unggulan
shop-control-invalid = Kontrol ini tidak valid.
shop-bundle-selection-invalid = Paket ini sudah tidak tersedia. Jalankan `/paket` lagi.
shop-featured-bundle-unavailable = Paket ini sudah tidak tersedia.
shop-skin-selection-invalid = Skin ini sudah tidak tersedia. Jalankan `/toko` lagi.
shop-skin-unavailable = Skin ini sudah tidak tersedia. Jalankan `/toko` lagi.
shop-video-selection-invalid = Video ini sudah tidak tersedia. Jalankan `/toko` lagi.
skin-video-unavailable = Video ini sudah tidak tersedia.
skin-no-variants = Tidak ada video level atau chroma untuk skin ini.
skin-variant-select-placeholder = Pilih level atau chroma
skin-variant-prompt = Pilih video level atau chroma untuk { $skin }.
shop-account-selection-invalid = Pilihan akun ini tidak valid.
shop-night-market-none = **Pasar Malam sedang tidak tersedia.**
shop-accessory-all-owned = Tidak ada aksesori yang tersedia saat ini.
skin-level = Level
skin-chroma = Chroma

bundles-currently-featured = Paket yang sedang ditampilkan di toko.
bundles-title = Paket unggulan
bundles-none-featured = Saat ini tidak ada paket unggulan.
bundles-select-placeholder = Pilih paket
bundles-price = Harga paket: { $price }
bundles-omitted = { $count ->
    [1] 1 paket tambahan tidak ditampilkan.
   *[other] { $count } paket tambahan tidak ditampilkan.
}
bundles-unmatched-items = { $count ->
    [1] 1 item paket tidak dapat diidentifikasi.
   *[other] { $count } item paket tidak dapat diidentifikasi.
}
bundles-hidden-items = { $count ->
    [1] 1 item paket tambahan tidak ditampilkan karena batas ukuran Discord.
   *[other] { $count } item paket tambahan tidak ditampilkan karena batas ukuran Discord.
}

balance-summary = Saldo Anda
balance-vp = VALORANT Points
balance-rp = Radianite Points
balance-kc = Kingdom Credits

command-status-name = status
command-status-description = Menampilkan status layanan VALORANT untuk suatu wilayah
option-status-region-name = wilayah
option-status-region-description = Wilayah yang ingin diperiksa (default mengikuti wilayah akun Anda)
status-title = Status VALORANT — { $region }
status-all-clear = Tidak ada insiden atau pemeliharaan aktif yang dilaporkan.
status-more = { $count ->
   *[other] { $count } entri lainnya tidak ditampilkan.
}

command-crosshair-name = crosshair
command-crosshair-description = Lihat dan salin crosshair Anda
command-crosshair-view-name = lihat
command-crosshair-view-description = Menampilkan profil crosshair, kode ekspor, dan pratinjau
crosshair-title = Crosshair — { $name }
crosshair-code-block = ```{ $code }```
crosshair-select-placeholder = Pilih profil crosshair
crosshair-current-profile = Profil saat ini
crosshair-more-profiles = { $count } profil lainnya tidak ditampilkan
crosshair-unavailable = Pengaturan crosshair tidak dapat dimuat. Coba lagi nanti.
crosshair-share-button = Bagikan
crosshair-refresh-button = Segarkan
crosshair-share-preview-description = Inilah yang akan diposting di kanal ini.
crosshair-share-post = Posting
crosshair-share-cancel = Batal
crosshair-share-success = Crosshair dibagikan.
crosshair-share-cancelled = Berbagi dibatalkan.
crosshair-share-guild-only = Crosshair hanya dapat dibagikan di kanal server.
crosshair-share-no-permission = BotFragg tidak dapat memposting gambar di kanal ini.
crosshair-share-cooldown = Anda bisa berbagi lagi dalam { $seconds } detik.
crosshair-share-failed = Crosshair tidak dapat dibagikan.

command-profile-name = profil
command-profile-description = Menampilkan profil VALORANT
profile-unranked = Tanpa peringkat
profile-rr = { $rr } RR
profile-winrate = { $percent }% WR
profile-peak = Puncak { $rank }
profile-level = Level { $level }
profile-xp = { $xp } / { $target } XP
profile-last-matches = Pertandingan competitive terbaru
profile-no-matches = Tidak ada pertandingan terbaru
profile-hs = { $percent }% HS
profile-acs = { $acs } ACS
profile-queue-competitive = Competitive

option-profile-user-name = pengguna
option-profile-user-description = Pengguna yang profilnya ingin Anda lihat
profile-user-not-sharing = Pengguna tersebut tidak membagikan profilnya.
profile-user-login-expired = Pengguna tersebut harus masuk ke Riot lagi.
profile-user-not-registered = Pengguna tersebut belum menautkan akun Riot.
setting-share-profile = Izinkan orang lain melihat profil saya lewat /profil
profile-cooldown = Anda bisa melihat profil lain dalam { $seconds } detik.

command-loadout-name = perlengkapan
command-loadout-description = Lihat skin VALORANT yang Anda gunakan
loadout-group-sidearms = Pistol
loadout-group-smgs-shotguns = SMG & Shotgun
loadout-group-rifles = Senapan
loadout-group-snipers-heavy = Sniper & Senjata Berat
loadout-group-melee = Jarak Dekat
loadout-group-other = Lainnya
loadout-empty = Tidak ada skin tematik yang dipakai
loadout-video-placeholder = Periksa skin yang dipakai
loadout-video-selection-invalid = Video ini sudah tidak tersedia. Gunakan `/perlengkapan` untuk memilih video lain.

# top.gg vote
command-vote-name = vote
command-vote-description = Beri suara untuk BotFragg di top.gg
vote-description = Beri suara setiap 12 jam agar lebih banyak pemain menemukan BotFragg.
vote-not-configured = Pemungutan suara tidak diatur untuk bot ini.
join-vote = Beri suara untuk BotFragg di top.gg agar lebih banyak pemain menemukannya.
moderation-unbanned = Anda tidak lagi dilarang menggunakan BotFragg.
moderation-banned = Anda dilarang menggunakan BotFragg. Hubungi pemilik bot jika Anda yakin ini adalah kesalahan.
