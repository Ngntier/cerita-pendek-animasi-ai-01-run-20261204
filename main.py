"""Cerita pendek untuk animasi AI — make.fun bounty.

Writes one original Indonesian short story to entry.txt.
"""

import os

STORY = (
    "Darman, tukang foto keliling di Jembatan Merah, punya kamera tua "
    "yang mencetak foto satu detik sebelum kejadian.\n"
    "\n"
    "Pagi itu, Bimo berlari mengejar layang-layang merah yang putus ke "
    "tengah jembatan. Darman mengangkat kamera. Jepret. Foto keluar: "
    "Bimo jatuh dari pagar jembatan.\n"
    "\n"
    "Darman berlari, kamera masih di lehernya. Jepret lagi -- foto "
    "kedua: tangannya sendiri kosong, tak sampai. Layang-layang itu "
    "menyangkut di kabel. Bimo memanjat pagar.\n"
    "\n"
    "Darman melempar kameranya ke sungai, melompat, dan menangkap "
    "pergelangan Bimo tepat saat kakinya lepas dari pagar. Kamera itu "
    "warisan ayahnya, satu-satunya harta Darman -- dan kini tenggelam, "
    "mencetak foto terakhir: dua tangan yang saling menggenggam. Bimo "
    "menatapnya, napas tersengal. \"Foto saya mana, Pak?\" Darman "
    "tertawa. \"Yang ini tidak perlu difoto.\""
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
