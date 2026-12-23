r"""Level 04 - File (kunci jawaban)

Jalankan: .\.venv\Scripts\python.exe jalankan.py 04_file kunci
"""

import csv
import json
from pathlib import Path


def tulis_teks(path, teks):
    Path(path).write_text(teks, encoding="utf-8")


def baca_teks(path):
    return Path(path).read_text(encoding="utf-8")


def tambah_baris(path, baris):
    with open(path, "a", encoding="utf-8") as f:
        f.write(baris + "\n")


def hitung_baris(path):
    return len(baca_teks(path).splitlines())


def tulis_csv(path, data):
    with open(path, "w", encoding="utf-8", newline="") as f:
        penulis = csv.DictWriter(f, fieldnames=["nama", "nilai"])
        penulis.writeheader()
        penulis.writerows(data)


def baca_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def simpan_json(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def muat_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None


def cari_baris(path, kata):
    kata = kata.lower()
    with open(path, encoding="utf-8") as f:
        return [baris.rstrip("\n") for baris in f if kata in baris.lower()]


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
