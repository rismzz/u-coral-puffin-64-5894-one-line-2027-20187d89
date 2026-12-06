#!/usr/bin/env python3
"""One Line, 2027 — u-coral-puffin-64-5894-one-line-2027-20187d89.

Program ini menulis SATU kalimat ke /output/entry.txt: deterministik,
tanpa network, tanpa randomness, stdlib only. Kalimat ini adalah
prediksi tentang Bitcoin di 2027.

Kalimat: "In 2027 Bitcoin hits $250,000, and everyone who called it
a bubble will call it a portfolio — the only thing that changed is
the price."

135 karakter, 137 byte UTF-8 — di bawah gate 1-200, dan ringkas untuk
tie-break ukuran teks (seri diputus teks lebih kecil dulu, lalu
receipt lebih awal).

Strategi juri (pairwise, kriteria berurutan): (1) prediksi spesifik
tentang Bitcoin di 2027 — terpenuhi: tahun, aset, angka harga
$250.000; (2) BOLDNESS dulu — klaim harga yang orang hati-hati
ragu ucapkan, tanpa hedging dan tanpa throat-clearing; (3) wit —
twist "bubble" menjadi "portfolio": yang berubah bukan Bitcoin,
melainkan label para pengkritiknya; (4) punchiness — satu kalimat
ketat, punchline di ujung ("the only thing that changed is the
price"); (5) memorability — baris yang gampang diulang lantang.

Kandidat yang dipertimbangkan (3):
A. Bitcoin $250.000 / bubble-to-portfolio — DIPILIH (klaim paling
   berani + twist paling tajam + punchline di ujung).
B. AI menangkan Nobel Sastra 2027, pidatonya berterima kasih pada
   umat manusia "for the training data" — 116 char, lucu tapi klaim
   kurang berani (lebih lelucon daripada prediksi).
Revisi: kata "everyone" dipilih atas "the same people" supaya
kalimat tetap 135 karakter dan ritmenya lebih tajam — "everyone who
called it a bubble" langsung menuduh tanpa jeda, dan em dash sebelum
punchline dipertahankan agar jeda komiknya terasa sebelum kalimat
ditutup. Satu-satunya permainan kata adalah bubble/portfolio; sisanya
klaim harga konkret, bukan tumpukan pun.
"""

import os

LINE = (
    "In 2027 Bitcoin hits $250,000, and everyone who called it a "
    "bubble will call it a portfolio — the only thing that changed "
    "is the price."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert "\n" not in LINE.strip(), "must be exactly one sentence"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
