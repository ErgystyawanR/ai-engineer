"""Tes otomatis untuk level 05 (modul & paket). Jangan diubah."""

import importlib
import math
import random
from pathlib import Path


def _luas_lingkaran(m):
    assert m.luas_lingkaran(1) == 3.14
    assert m.luas_lingkaran(7) == round(math.pi * 49, 2)


def _nama_hari(m):
    assert m.nama_hari("2026-12-23") == "Rabu"
    assert m.nama_hari("2026-12-27") == "Minggu"
    assert m.nama_hari("2026-12-21") == "Senin"


def _pilih_acak(m):
    daftar = ["batu", "gunting", "kertas"]
    for seed in (0, 42, 99):
        assert m.pilih_acak(daftar, seed) == random.Random(seed).choice(daftar)


def _kali_tiga(m):
    berkas = Path(__file__).parent / "bantuan_ku.py"
    assert berkas.exists(), "file bantuan_ku.py belum dibuat"
    modul = importlib.import_module("bantuan_ku")
    assert modul.kali(3, 4) == 12
    assert m.kali_tiga(2, 3, 4) == 24
    assert m.kali_tiga(1, 0, 9) == 0


def _selisih_hari(m):
    assert m.selisih_hari("2026-01-01", "2026-01-31") == 30
    assert m.selisih_hari("2026-01-01", "2026-01-01") == 0
    assert m.selisih_hari("2026-01-31", "2026-01-01") == -30


DAFTAR = [
    ("1. luas_lingkaran", _luas_lingkaran),
    ("2. nama_hari", _nama_hari),
    ("3. pilih_acak", _pilih_acak),
    ("4. kali_tiga + bantuan_ku.py", _kali_tiga),
    ("5. selisih_hari", _selisih_hari),
]


def jalankan(modul):
    lulus = 0
    for nama, fungsi in DAFTAR:
        try:
            fungsi(modul)
        except NotImplementedError:
            print(f"[ ] {nama} - belum dikerjakan")
        except AssertionError as e:
            print(f"[X] {nama} - belum tepat" + (f" ({e})" if str(e) else ""))
        except Exception as e:
            print(f"[X] {nama} - error {type(e).__name__}: {e}")
        else:
            print(f"[V] {nama} - LULUS")
            lulus += 1
    total = len(DAFTAR)
    print(f"\nSkor: {lulus}/{total} lulus")
    if lulus < total:
        raise SystemExit(1)
