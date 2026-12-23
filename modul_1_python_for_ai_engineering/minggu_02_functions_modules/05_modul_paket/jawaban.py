r"""Level 05 - Modul, Paket, dan Library Bawaan (kunci jawaban)

Jalankan (dari D:\BelajarPython): .\.venv\Scripts\python.exe jalankan.py 05_modul_paket kunci
"""

import math
import random
from datetime import date

import bantuan_ku


def luas_lingkaran(r):
    return round(math.pi * r * r, 2)


def nama_hari(tanggal):
    nama = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
    return nama[date.fromisoformat(tanggal).weekday()]


def pilih_acak(daftar, seed):
    return random.Random(seed).choice(daftar)


def kali_tiga(a, b, c):
    return bantuan_ku.kali(a, b) * c


def selisih_hari(awal, akhir):
    return (date.fromisoformat(akhir) - date.fromisoformat(awal)).days


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
