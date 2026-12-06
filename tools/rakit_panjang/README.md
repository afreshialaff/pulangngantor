# Rakit video panjang 16:9 (dipakai pertama kali untuk Ramayana Part 3, 6 Des 2026)

Alur (path masih tertulis `/tmp/w`, ubah bila perlu):
1. `layout.py`: ukur VO (awal/akhir bicara, jeda napas), pilih klip per scene (versi `_v2`/`_fix`), hitung timeline. Transisi: fade 0,5 dtk dalam bagian, fadeblack 0,9 dtk antar bagian (kolom `bagian` di scenes.json), intro fade 0,6, outro fadeblack 1,0.
2. `mkalpha.py` + `dewm.py`: hapus bintang Gemini 1080p (kotak 120x120 di x=1679,y=839). Peta bentuk dari batas bawah piksel di 916 frame (`alpha_lo_1080p.npy`); model hamburan putih f = 0,68 b + 75,9; pembalikan, lalu koreksi frekuensi rendah dari inpaint tepi dan cincin tipis. Tanpa crop.
3. `prep.py`: tiap klip: matikan audio, perlambat <= 1,12x supaya pas slot (sisa: tahan frame akhir di bawah transisi), hapus bintang, simpan perantara.
4. `assemble.py` lalu `final.py`: xfade per bagian, lalu gabung intro + bagian + outro, subtitle ASS dibakar, audio dari `mix.py`.
5. `subs.py`: subtitle dari teks scene; batas baris dikunci ke jeda napas VO (122 dari 128 batas dalam 0,25 dtk dari jeda). Bukan ASR.
6. `music.py` + `mix.py`: backsound orisinal (MIDI, FluidSynth + TimGM6mb) per suasana scene; di bawah VO -21 dB, jeda -9 dB; loudnorm -14 LUFS.
Dibutuhkan: pip `pretty_midi pyfluidsynth opencv-python-headless`.
