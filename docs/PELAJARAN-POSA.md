# Pelajaran POSA

(Diisi tiap run: 3 perbaikan, minimal satu diterapkan, dengan angka sebelum/sesudah.)

## 2026-11-25 (run terjadwal, Ramayana Part 1)
1. STATUS.md tertinggal dari kenyataan: tertulis "prompt_video", padahal di Downloads sudah ada 26 gambar, 26 klip, VO, dan video final 426 dtk. Terapkan: tiap run mulai dengan membaca isi Downloads/<topik>/ sebelum memilih tahap (dilakukan; menghemat tahap 2-5).
2. QC menangkap true peak -0.2 dBTP (batas -1,0) dan loudness -13,0 LUFS; perbaikan cukup di audio, tanpa render ulang video. Tambahkan limiter (alimiter/loudnorm TP=-1.5) di akhir rakit.
3. metadata.json dari alur lama belum punya kata_kunci_utama; samakan templat metadata dengan syarat qc_lint.
- Upload 25 Nov: video .part-* (4 potong, 90 MB) di repo berhasil; upload selesai ±70 dtk. Caption gagal (token tanpa scope youtube.force-ssl) dan playlist gagal (409); perlu token OAuth dengan scope caption.

## 2026-11-25 (run terjadwal malam, tanpa topik yang bisa dimajukan)
1. Push ditolak (403: repo tidak masuk daftar repo yang diizinkan untuk sesi terjadwal; 0 commit sampai ke main). Perbaikan: pemilik membuat ulang tugas terjadwal dari chat yang sudah menambahkan repo pulangngantor. Diterapkan di run ini: cek `git push --dry-run` di awal, hasil ditulis sebagai berkas baru + patch di Downloads.
2. STATUS.md tidak mencatat bahwa Ramayana 2-4 ditahan; informasinya hanya ada di HANDOFF di Downloads. Diterapkan: alasan tahan kini tercatat di STATUS.md (versi run ini).
3. Ada produksi di luar tabel (Short "Bumi berhenti 5 detik", 93,0 dtk, berkas bertanggal run yang sama). Usul: tiap sesi produksi, HEXA atau POSA, menambah barisnya di STATUS.md agar tidak ada kerja ganda.


## 2026-11-25 (run terjadwal susulan, 23.52 WIB)
1. Dua run POSA berdempetan: berkas run sebelumnya ditulis sekitar 9 detik setelah run ini dipicu. Diterapkan: cek Downloads/POSA-run-*/ sebelum mulai; hasilnya diperiksa (`git apply --check` lolos) dan dipakai ulang, 0 usulan ganda.
2. Push ditolak di 2 dari 2 run malam ini (403), 0 commit sampai ke main; alat add_repo juga tidak tersedia di run ini. Tugas terjadwal perlu dibuat ulang dengan akses repo sebelum jadwal Senin-Jumat 08.17 WIB berikutnya.
3. QC Short "Bumi berhenti 5 detik" (produksi di luar tabel) mencatat logo bintang kanan bawah dihapus di S01-S12, padahal prompt tugas HEXA melarang menghapus tanda air AI Flow/Veo. Usul: pemilik memutuskan sebelum unggah; tambahkan cek ini ke QC.

## 2026-11-26 (run terjadwal 00.04 WIB, posting Short atas permintaan pemilik)
1. Templat jadwal selalu memicu tahap=upload, yang berhenti bila upload.json ada: video private yang dijadwalkan tidak akan pernah publik. Diterapkan: docs/templat/jadwal-posa.yml memilih tahap=publish bila upload.json ada (belum diuji lewat run jadwal).
2. Cek ulang Voynich: true peak +0,2 dBTP (batas -1,0), review.json tanpa status. Ukur true peak (ebur128 peak=true), jangan mengandalkan setelan limiter; ditandai gagal.
3. Playlist gagal 409 pada upload pertama (2 dari 2 upload POSA); menjalankan tahap=publish sesudahnya berhasil (1 dari 1, Short Bumi). Usul: upload.py mencoba ulang playlist dengan jeda; tambahkan juga --format short ke qc_lint.py (Short ini tayang tanpa lint otomatis).

## 2026-11-26 (run terjadwal malam, tanpa topik yang bisa dimajukan)
1. Short pertama tayang tanpa lint otomatis. Diterapkan: `tools/qc_lint.py --format short` (87-95 dtk, 1080x1920, momen jawaban <=30 dtk, tanpa chapter/intro/outro). Short Bumi: sebelum 1 GAGAL palsu (aturan 360 dtk), sesudah 0 GAGAL; keluaran mode panjang di 6 folder produksi tidak berubah. `rakit_video.py --format short` belum dibuat.
2. Voynich GAGAL hanya di audio: limiter dengan oversampling 192 kHz menurunkan true peak +0,2 menjadi -1,3 dBTP, loudness -13,8 menjadi -14,2 LUFS, video disalin tanpa render ulang. Usul: pakai rantai ini di akhir rakit.
3. STATUS.md kini mencatat 4 run terjadwal (25-26 Nov) tanpa produksi baru karena topik menunggu keputusan pemilik. Usul: pemilik menaruh satu baris "topik berikutnya + format" di STATUS.md, atau jadwal POSA dijeda sampai ada pilihan, supaya run tidak berulang tanpa produksi.

## 2026-11-26 (sesi pemilik, Ramayana Part 2 gambar dan VO)
1. Agen Flow salah saat rename/hapus massal (1 gambar benar terbuang, 4 judul tertukar). Diterapkan: verifikasi judul lewat teks footer tiap tile sesudahnya (sebelum 39/43 judul benar, sesudah 43/43). Hapus gambar secara manual.
2. VO satu take 10:46 pada permintaan 135 kata/menit; sesudah atempo 1,3 jadi 8:17. Usul: minta tempo lebih cepat di style prompt dan ukur sebelum membuat prompt klip.
3. Estimasi durasi klip dari kata (479 dtk) meleset dari ukuran VO (521 dtk). Diterapkan: build.py memakai durasi.json hasil penyelarasan jeda; 2 scene dipangkas ke batas 15 dtk.
- 27 Nov (klip Nexabot): jangan minta elemen samar (siluet wajah) "menjadi terang", wajahnya bisa berganti; minta tetap sama dari awal sampai akhir. Adegan "kalah tapi selamat" jangan memakai sinar/ledakan di akhir. QC tiap klip dengan contact sheet 1-2 fps; lompatan gambar di ujung bisa dibereskan dengan potong + perlambat tanpa generate ulang.
- 27 Nov (rakit Part 2): subtitle bisa disejajarkan akurat tanpa Whisper memakai espeak-ng + DTW per scene (akhir kalimat jatuh di jeda VO). Render transisi sebagai potongan kecil lalu concat, jauh lebih ringan daripada satu rantai xfade 43 input.
- 27 Nov: pemilik memutuskan logo Gemini yang terlihat boleh dihapus (Google juga menyediakan toggle Settings > Media Watermark sejak Agustus 2026). Untuk produksi berikutnya: matikan toggle itu di Flow sebelum generate gambar, supaya tidak perlu hapus logo di klip.

## 2026-11-27 (run terjadwal siang)
1. Ramayana Part 2 terunggah tanpa review.json di folder produksi (qc_lint sesudahnya: 0 GAGAL, -14,6 LUFS, -1,1 dBTP; QC belum lengkap). Usul: tulis review.json sebelum unggah, jalur mana pun.
2. Push ditolak lagi (403); run 26 Nov malam sempat lolos dry-run. Diterapkan: hasil run disimpan sebagai patch di Downloads/POSA-run-2026-11-27/, tanpa mencoba push ulang.
3. Run terjadwal 25-27 Nov berulang kali berhenti karena topik menunggu keputusan. Usul: pemilik menulis satu baris "topik berikutnya + format" di STATUS.md, atau jadwal dijeda.

## 2026-11-27 (run terjadwal sore)
1. Keputusan yang ditunggu tersebar di catatan run (5 run sebelumnya, 25-27 Nov, 0 produksi baru oleh run terjadwal). Diterapkan: blok "Antrean pemilik" di atas tabel STATUS.md (sebelum 0 tempat isian, sesudah 3 baris: topik, format, Voynich). Efeknya belum teruji.
2. Salinan repo di ruang kerja berstatus detached HEAD dan main lokal tertinggal 28 commit; dry-run push ditolak (non-fast-forward) padahal akses ada. Usul: `git checkout main && git pull --rebase origin main` sebelum dry-run, dan bedakan 403 dari non-fast-forward.
3. Run siang menyimpan hasil sebagai patch karena push 403; run ini memeriksa Downloads/POSA-run-*/ dan menerapkannya (`git apply --check` lolos, 2 berkas, +15/-1 baris), jadi catatannya tidak hilang.


## 2026-11-27 (Short pareidolia, sesi interaktif)
1. Ada dua browser Chrome tersambung; VO pertama terunduh ke komputer yang salah dan harus dibuat ulang. Usul: pastikan browser di komputer yang folder Downloads-nya tersambung sebelum mengunduh.
2. 14 gambar diminta dalam satu pesan ke agen Flow: 11 lolos QC, 3 diperbaiki lewat edit (semak jadi harimau sungguhan, posisi lengan robot salah, poster berhuruf). Usul: untuk benda "mirip X", tulis juga larangan "bukan X sungguhan".
3. Pengetikan prompt panjang (5.712 karakter) putus di tengah; isi kotak dicek lewat panjang teks dan kode scene sebelum dikirim.

## 2026-11-28 (Short pareidolia, klip Nexabot)
1. File hasil Nexabot ada di domain supabase.co yang sempat ditolak Chrome ASUS (Privacy error), dan hasil bisa kedaluwarsa. Usul: uji unduh satu klip dulu sebelum generate scene berikutnya.
2. Sesi tersambung ke browser komputer lain tanpa disadari; unduhan S02 tidak masuk Downloads ASUS. Usul: cek deviceId browser sebelum generate, bukan sesudah unduh.

## 2026-11-28 (run terjadwal malam, Short pareidolia menunggu klip)
1. Produksi sudah di tahap 4 tetapi paket teks belum lengkap. Diterapkan: naskah.json, pelafalan.md, draf metadata.json, aset.md (sebelum 0 dari 4 berkas, sesudah 4 dari 4); qc_lint kini bisa memeriksa naskah dan metadata.
2. VO belum diukur sesudah dibuat: -16,5 LUFS, true peak +1,1 dBTP. Usul: ukur di tahap 5; rantai volume +2,5 dB + limiter 192 kHz memberi -15,1 LUFS, -2,0 dBTP (uji pada VO saja).
3. Permintaan durasi 1,5-2,5 menit (VO 127,11 dtk) bertabrakan dengan batas Short 87-95 dtk. Usul: tanyakan dan catat keputusan durasi sebelum VO dibuat; lint tidak dilonggarkan tanpa persetujuan.

## 2026-11-28 (run terjadwal 19.05 WIB, klip pareidolia 3/14)
1. Cek klip dikerjakan manual tiap run. Diterapkan: `tools/qc_klip.py` (kelengkapan, 1080x1920, 24 fps, durasi vs `cuts.json`, lembar kontak 4 fps); sebelum 0 alat, sesudah 1; hasil run: 3/14 klip, 3 lolos teknis.
2. S02 lolos teknis (11,03 dtk untuk slot 10,65) tetapi sekitar 2 dtk terakhir berupa dissolve dua sudut gambar. Lolos teknis belum berarti lolos visual: lihat lembar kontak, terutama ujung klip.
3. Catatan proses di Downloads (18.44 WIB) menyebut produksi klip ditunda, padahal S02 dan S03 muncul sesudahnya. Usul: cek ulang isi folder klip tepat sebelum menulis laporan (dilakukan di run ini).

## 2026-11-28 (sesi lanjutan, klip S02-S14)
1. 13 klip + 2 ulang: 11 dari 13 klip pertama bisa dipakai tanpa catatan berat; S02 ghosting dan S12 elemen hilang. Ulang S12 dengan larangan spesifik berhasil; ulang S02 dengan instruksi "tahan bingkai akhir" malah menggandakan karakter. Usul: untuk cacat di ujung klip, potong dan perlambat dulu sebelum generate ulang.
2. Tab Chrome berganti ID beberapa kali dan tidak bisa discreenshot; membuka tab baru di alamat yang sama memulihkan, hasil generate tetap ada di daftar.
- 28 Nov 2026 (pareidolia): periksa klaim angka ke sumber (per metode, bukan angka gabungan) SEBELUM VO direkam; kesalahan 58% baru ketahuan sesudah video jadi.

## 2026-11-28 (Short Sinyal Wow!, klip Nexabot)
1. Prompt video ditulis sebelum gambar jadi dan beberapa aksinya tidak cocok dengan isi gambar. Diterapkan: semua 14 prompt disesuaikan dengan gambar final sebelum generate (gerak kecil, hanya benda yang sudah ada).
2. Kata "pulses once" pada S05 menghasilkan ledakan cahaya. Usul: untuk efek cahaya, tulis "steady, no burst, no orb, no sparks"; versi ulang dengan kalimat itu bersih (1 kali ulang dari 14 scene).
3. Popup "Cooldown Booster" berbayar muncul bila Generate ditekan saat jeda Unlimited. Usul: baca teks tombol (Generate/Wait) dulu; tutup popup tanpa membeli.

## 2026-11-28 (run terjadwal 22.00 WIB, Sinyal Wow berbarengan dengan sesi lain)
1. Dua sesi menyentuh topik yang sama: commit klip masuk di tengah run ini. Usul: sesi yang sedang produksi menulis baris "sedang dikerjakan (jam)" di STATUS.md sebelum mulai; run terjadwal cek jam berkas Downloads sebelum memilih tahap (dilakukan di run ini, perakitan ganda dihindari).
2. Sinyal Wow tidak ada di tabel STATUS.md. Diterapkan: barisnya ditambahkan (sebelum 0 baris, sesudah 1).
3. Menyalin klip dari ASUS: satu panggilan berisi 15 berkas hanya berhasil 2 (13 "wall-clock timeout"); satu berkas per panggilan berhasil 13 dari 13 (sampai 22,8 MB). Usul: salin satu per satu.

## 2026-11-29 (rakit Short Sinyal Wow!)
1. cuts.json dari tebakan jeda salah di S04-S06 (sekitar 3 dtk) karena ejaan huruf "6EQUJ5" berjeda panjang. Diterapkan: diperiksa dengan DTW seluruh naskah sebelum merakit; usul: potong_vo selalu diverifikasi DTW sebelum durasi klip ditetapkan (di sini klip S04 jadi kependekan 2 dtk dan harus diperlambat).
2. Render menahan 3 klip mentah di RAM dan terbunuh (7 GB). Diterapkan: tiap klip disiapkan ke FFV1 lalu dibaca berurutan; render ulang selesai.
3. Salin 116 MB ke ASUS gagal 2 dari 2 (batas waktu); 43 MB berhasil. Usul: salin versi <=45 MB.

## 2026-11-29 (unggah Sinyal Wow)
1. Jalur POSA belum bisa menjadwalkan unggahan. Diterapkan: input `publish_at` (publishAt YouTube) di upload.py dan produksi-posa.yml; 1 dari 1 jadwal tercatat sesuai di YouTube. Tayang otomatisnya belum teruji karena video langsung dipublikasikan.
2. Subtitle API masih gagal (403 scope) pada unggahan ini juga; perlu token dengan scope youtube.force-ssl.

## 2026-11-30 (run terjadwal, klip Ramayana Part 3 39/48)
1. `tools/qc_klip.py` hanya bisa Short. Diterapkan: `--format panjang` (slot dari durasi.json, 1920x1080, lembar 1 fps); sebelum 0 dari 39 klip panjang bisa dicek otomatis, sesudah 39/39. Mode Short hanya diuji dengan folder klip kosong (0/14 terbaca).
2. Lolos teknis 39/39, tetapi 16 klip punya temuan visual, sebagian besar transisi/kembali ke bidikan awal di sekitar 2-3 dtk terakhir. Usul: periksa tiap batch 5-10 klip sebelum lanjut, dan perhatikan ujung klip pada 3-6 fps; lembar 1 fps melewatkan sebagian dissolve.
3. Tabel STATUS.md tertinggal (tertulis "prompt_video, gambar" padahal 39 klip sudah ada). Diterapkan: baris Part 3 diperbarui. Usul: sesi interaktif memperbarui tabel, bukan hanya catatan di bawahnya.


## 2026-12-06 (klip Ramayana Part 3 via Nexabot)
1. Nexabot sering menutup klip dengan dissolve/loop kembali ke bingkai awal, dan kadang menambah tokoh. Diterapkan: prompt diperkuat ("one single continuous take", hanya tokoh di bingkai awal, "final frame is a later, calmer moment, never return to the opening pose, no loop") plus negatif "no dissolve, no crossfade, no double exposure"; slider durasi = ceil(VO). Dari 9 klip baru, 7 bersih di percobaan pertama atau kedua; S34 v2 masih punya dissolve kecil.
2. Cacat hanya di ujung: potong sebelum cacat lalu perlambat (`setpts`) sampai pas VO, `-an`, crf 20, `-t` sedikit di atas VO. Berkas >25 MB tidak bisa dikomit dari folder outputs: kirim dulu lewat SendUserFile lalu komit dengan fileUuid.
3. Hasil Nexabot kedaluwarsa: unduh segera setelah selesai. Jeda Generate sekitar 1-2 menit; tab Chrome bisa tertidur (0x0), buka tab baru dan atur ulang mode/resolusi. `browser_batch` dengan >11 wait 10 dtk bisa timeout.
4. Usul: periksa tiap klip baru (lembar kontak + selisih frame) sebelum generate berikutnya agar ulang bisa langsung dalam batch.

## 2026-12-06 (rakit video panjang Ramayana Part 3)
1. Hapus bintang Gemini 1080p: pembalikan alpha putih saja meninggalkan bidang gelap dan garis tepi. Diterapkan: model f = 0,68 b + 75,9, koreksi frekuensi rendah dari inpaint tepi, lalu cincin tipis (bersih di 8 dari 8 sampel; cincin lebar menimbulkan noda di latar bertekstur). Peta bentuk dari batas bawah piksel di ~900 frame.
2. Subtitle bocor "\N" tampil harfiah akibat prioritas operator `chr(92)+'N'.join(...)`. Diterapkan: periksa satu frame berisi subtitle sebelum render penuh; render 1,1 GB dua kali (tiap ulang 25 menit).
3. xfade menolak input dengan timebase berbeda (intro/outro vs perantara). Diterapkan: `fps=24,settb=1/24` pada tiap input.
4. Klip hanya sedikit lebih panjang dari VO, jadi slot ditambah transisi + jeda harus diisi perlambatan: dibatasi 1,12x, sisa ditahan di bawah transisi. Usul: minta Nexabot durasi VO+2 dtk untuk klip berikutnya.
5. Keluaran crf 18 untuk 10 menit 1080p = 1,1 GB: tak bisa dikirim. Versi 5 Mbps (320 MB) berhasil dikirim lewat SendUserFile lalu ditulis ke laptop.
