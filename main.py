# -*- coding: utf-8 -*-
"""Cerita Pendek Terbaik untuk Animasi AI: a complete short story.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: 1 to 1000 characters, written in Indonesian. A complete short story
built to be turned into an AI animation: one boy, one broken kite, one
grandfather's note, and a prayer that finally arrives. 659 characters.
"""

import os

ENTRY = (
    "Raka menemukan layang-layang kakeknya tersangkut di pohon mangga\u2014kertasnya "
    "sobek, ekornya putus, tapi di sayapnya masih ada tulisan: 'Terbanglah, "
    "meski angin tak selalu kencang.' Semalaman ia memperbaikinya dengan benang "
    "sisa dan lem dapur. Pagi harinya, di lapangan desa, layang-layang itu naik "
    "goyah, menukik, lalu\u2014ditiup angin pertama musim kemarau\u2014melayang tinggi "
    "menari di atas sawah. Raka tertawa sambil menangis: untuk pertama kalinya "
    "sejak kakek pergi, langit terasa dekat lagi. Ketika benang putus dan "
    "layang-layang itu menghilang ke arah matahari, Raka tidak mengejarnya. Ia "
    "sudah tahu: yang terbang bukan kertas, melainkan doa yang akhirnya sampai."
)

assert ENTRY.strip() and len(ENTRY) <= 1000 and "\n" not in ENTRY
# No leading/trailing whitespace: the gate counts every character.
assert ENTRY == ENTRY.strip()


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
