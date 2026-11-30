#!/usr/bin/env python3
"""QC awal klip (tahap 4): kelengkapan, resolusi, fps, durasi vs slot VO, lembar kontak.

python tools/qc_klip.py data/produksi/<tgl> --klip <folder S01.mp4..> [--sheet <folder>]

Short (default): slot VO dibaca dari <folder produksi>/cuts.json (daftar batas detik), 1080x1920.
--format panjang: slot dari <folder produksi>/durasi.json ({"S01": detik, ...}), 1920x1080, lembar 1 fps.
Lembar kontak tetap harus dilihat mata: morphing, dissolve, atau wajah berubah tidak terdeteksi otomatis.
"""
import argparse
import json
import os
import subprocess
import sys


def probe(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=width,height,r_frame_rate:format=duration", "-of", "json", path])
    d = json.loads(out)
    s = d["streams"][0]
    return s["width"], s["height"], s["r_frame_rate"], float(d["format"]["duration"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("produksi")
    ap.add_argument("--klip", required=True)
    ap.add_argument("--sheet", help="folder keluaran lembar kontak (Short 4 fps, panjang 1 fps)")
    ap.add_argument("--format", choices=["short", "panjang"], default="short")
    a = ap.parse_args()
    panjang = a.format == "panjang"
    berkas = "durasi.json" if panjang else "cuts.json"
    with open(os.path.join(a.produksi, berkas), encoding="utf-8") as f:
        data = json.load(f)
    if panjang:
        slots = sorted(data.items())
    else:
        slots = [(f"S{i:02d}", s - m) for i, (m, s) in enumerate(zip(data, data[1:]), 1)]
    ukuran, fps_lembar, lebar = ((1920, 1080), 1, 384) if panjang else ((1080, 1920), 4, 270)
    if a.sheet:
        os.makedirs(a.sheet, exist_ok=True)
    kurang, masalah = [], 0
    for nama, slot in slots:
        path = os.path.join(a.klip, nama + ".mp4")
        if not os.path.exists(path):
            kurang.append(nama)
            continue
        w, h, fps, dur = probe(path)
        sebab = []
        if (w, h) != ukuran:
            sebab.append(f"resolusi {w}x{h}")
        if fps != "24/1":
            sebab.append(f"fps {fps}")
        if dur + 0.001 < slot:
            sebab.append("lebih pendek dari slot VO")
        masalah += bool(sebab)
        print(f"{nama}: {dur:.2f} dtk / slot {slot:.2f} dtk, {w}x{h} {fps} -> {'; '.join(sebab) or 'OK teknis'}")
        if a.sheet:
            baris = -(-int(dur * fps_lembar + 0.999) // 8)
            subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", path, "-vf",
                                   f"fps={fps_lembar},scale={lebar}:-1,tile=8x{baris}", "-frames:v", "1",
                                   os.path.join(a.sheet, nama + ".jpg")])
    print(f"Ada {len(slots) - len(kurang)}/{len(slots)} klip; belum ada: {', '.join(kurang) or '-'}")
    sys.exit(1 if kurang or masalah else 0)


if __name__ == "__main__":
    main()
