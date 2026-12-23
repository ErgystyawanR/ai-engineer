r"""Pintasan menjalankan latihan dari folder mana pun.

Contoh (dari D:\BelajarPython):
    .\.venv\Scripts\python.exe jalankan.py 01_dasar
    .\.venv\Scripts\python.exe jalankan.py 01_dasar kunci
    .\.venv\Scripts\python.exe jalankan.py 06_oop
"""

import subprocess
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    nama = sys.argv[1]
    kunci = len(sys.argv) > 2 and sys.argv[2] == "kunci"
    berkas = "jawaban.py" if kunci else "latihan.py"
    cocok = sorted(AKAR.glob(f"modul_*/**/{nama}/{berkas}"))
    if not cocok:
        print(f"Folder '{nama}' dengan {berkas} tidak ditemukan.")
        raise SystemExit(1)
    print(f"Menjalankan: {cocok[0].relative_to(AKAR)}\n")
    raise SystemExit(subprocess.call([sys.executable, str(cocok[0])]))


if __name__ == "__main__":
    main()
