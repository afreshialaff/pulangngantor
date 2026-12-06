# QC klip Ramayana Part 3 (tahap 4), run terjadwal 30 Nov 2026

Sumber: `Downloads/RAMAYANA PART 3/CLIP VIDEO/` di ASUS, dibaca sekitar 13.45 WIB. Klip tidak diubah.

## Hasil teknis
- Ada 39 dari 48: S01-S39. **Belum ada: S40-S48** (di folder klip tidak ada, di daftar akar Downloads juga tidak terlihat).
- 39/39: 1920x1080, 24 fps, durasi >= VO per scene (`durasi.json`). Tidak ada berkas identik. blackdetect/freezedetect tanpa temuan. Klip membawa trek audio: matikan saat rakit.
- Perintah: `python tools/qc_klip.py <folder produksi> --klip <folder klip> --format panjang --sheet <folder lembar>`

## Hasil visual
Cara: lembar kontak 1 fps (39 klip), deteksi lompatan antar frame, lalu potongan 3-6 fps di bagian akhir. Bagian awal sebagian klip hanya dilihat 1 fps, jadi cacat singkat bisa terlewat. Waktu di bawah perkiraan (+-0,3 dtk). "Potong+lambat" = potong sebelum cacat lalu perlambat sampai pas VO (cara Part 2); angka = kecepatan.

| Scene | VO (dtk) | Temuan | Mulai sekitar | Usulan |
|---|---|---|---|---|
| S09 | 9,68 | dissolve, lalu tokoh ketiga berbaju putih muncul | 8,2 | generate ulang |
| S13 | 11,36 | Laksmana hilang dari bingkai lalu muncul lagi lewat dissolve | 9,4 | generate ulang |
| S39 | 10,57 | sepuluh kepala Rahwana melebur jadi satu | 8,4 | generate ulang |
| S24 | 11,48 | crossfade bayangan ganda kembali ke bidikan awal | 9,9 | generate ulang, atau potong+lambat 0,85x |
| S34 | 10,95 | Sinta tampak ganda saat transisi | 9,1 | generate ulang, atau potong+lambat 0,83x |
| S02 | 9,74 | kembali ke bidikan awal (dissolve) | 9,4 | potong+lambat 0,97x |
| S10 | 10,30 | kembali ke bidikan awal | 9,4 | potong+lambat 0,91x |
| S21 | 9,88 | lompat ke bidikan awal | 9,1 | potong+lambat 0,92x |
| S28 | 11,42 | lompat ke bidikan lebar | 10,6 | potong+lambat 0,93x |
| S31 | 11,43 | lompat ke bidikan awal | 10,4 | potong+lambat 0,91x |
| S14 | 10,14 | lompat ke bidikan awal sesudah slot VO | 10,2 | cukup potong di durasi VO |
| S20 | 11,93 | lompatan kecil bingkai/cahaya | 9,7 | terima, kecuali mengganggu |
| S22 | 10,00 | dissolve ke bidikan kereta jauh | 8,9 | keputusan pemilik (terbaca seperti pindah bidikan) |
| S23 | 10,95 | dissolve ke bidikan jauh | 9,8 | keputusan pemilik |
| S38 | 12,38 | garis cahaya emas di jembatan (prompt memang minta jembatan bercahaya); bayangan transparan sesaat | 9,9 | keputusan pemilik |
| S32 | 11,91 | mata Hanoman menyala sampai wajah silau di akhir | 10,5 | keputusan pemilik |

23 klip lain tidak menunjukkan cacat pada pemeriksaan ini. Bintang Gemini kanan bawah masih terlihat (izin hapus yang tercatat dari 27 Nov; dikerjakan saat rakit).

## Belum diperiksa
- Gambar upscale tidak dibandingkan dengan bingkai awal klip.
- VO belum didengarkan; persetujuan pemilik atas suara belum tercatat.
- `naskah.json`, `metadata.json`, `review.json` belum ada di folder ini.

## Update 6 Des 2026: klip S40-S48 dibuat, klip anomali diperbaiki (sesi interaktif, Nexabot)
Folder klip: `Downloads/RAMAYANA PART 3/CLIP VIDEO/`. Semua berkas baru; berkas asli pemilik tidak diubah. Sekarang 48/48 klip ada. Nexabot: Start Frame to Video, 1080p, Landscape, Unlimited (0 kredit). Output 1920x1080, 24 fps, trek audio ikut (matikan saat rakit). Bintang Gemini masih ada (hapus saat rakit).

### Klip baru S40-S48
| Scene | Berkas pakai | Hasil |
|---|---|---|
| S40 | S40_v2 | v1 dissolve kembali ke bingkai awal ~9,7 dtk; v2 bersih |
| S41 | S41 | bersih (12 dtk, VO 10,95) |
| S42 | S42 | bersih |
| S43 | S43_v2 | v1 ledakan lalu crossfade ke Rama menarik busur lagi; v2 bersih |
| S44 | S44 | stabil |
| S45 | S45 | diterima; Rama keluar bingkai karena push-in ke Sinta (prompt minta Rama berpaling) |
| S46 | S46 | diterima; lompatan komposisi kecil ~7,4 dtk |
| S47 | S47 | pan halus, burung muncul |
| S48 | S48_v2 | v1 perempuan berbaju emas baru masuk ~6 dtk; v2 bersih |

### Klip lama yang diperbaiki
| Scene | Berkas pakai | Cara / hasil |
|---|---|---|
| S09 | S09_v2 | generate ulang: tanpa dissolve/tokoh ketiga; ada lompatan lebar ke close-up ~6,6 dtk (dapat diterima) |
| S13 | S13_v2 | empat tokoh tetap ada, bersih |
| S24 | S24_v2 | bersih (Laksmana ada sesuai bingkai awal) |
| S34 | S34_v2 | satu Sinta saja; dissolve singkat (~0,5 dtk) ke close-up Sinta sekitar 7,5 dtk, terbaca seperti pindah bidikan: keputusan pemilik |
| S39 | S39_v2 | sepuluh kepala tetap, sangat halus |
| S02, S10, S14, S21, S28, S31 | `Sxx_fix` | potong sebelum cacat + perlambat sampai pas VO (tanpa audio, crf 20); ujung diperiksa stabil |

### Masih keputusan pemilik
- S20 (terima), S22, S23, S32, S38 (terima atau ulang), catatan S45/S46, S09_v2 dan S34_v2 (pindah bidikan di tengah).
- Belum dikerjakan: persetujuan suara VO, rakit, hapus bintang Gemini, judul/thumbnail, metadata. Tidak ada tahap 8 (tanpa jadwal/unggah).
