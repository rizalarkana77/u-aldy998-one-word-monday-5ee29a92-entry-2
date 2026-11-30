#!/usr/bin/env python3
"""Satu kata untuk hari Senin.

Skrip kecil ini menuliskan satu kata pilihan ke berkas entry.txt.
Folder tujuan diambil dari variabel lingkungan MAKEFUN_OUTPUT_DIR;
kalau variabel itu tidak diisi, dipakai folder /output. Folder akan
dibuat lebih dulu bila belum ada, supaya skrip tidak gagal hanya
karena tempat menulisnya belum tersedia.

Tidak ada acak-acakan di sini: setiap dijalankan, hasilnya selalu
sama persis, satu baris berisi satu kata.
"""

import os
from pathlib import Path

# Kata yang dipilih untuk mewakili hari Senin.
KATA_PILIHAN = "Buffering"


def folder_tujuan() -> Path:
    """Tentukan folder tempat entry.txt akan ditulis."""
    dari_env = os.getenv("MAKEFUN_OUTPUT_DIR")
    return Path(dari_env) if dari_env else Path("/output")


def main() -> None:
    folder = folder_tujuan()
    folder.mkdir(parents=True, exist_ok=True)
    berkas = folder / "entry.txt"
    berkas.write_text(KATA_PILIHAN + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
