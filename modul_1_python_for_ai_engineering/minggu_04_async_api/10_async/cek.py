"""Tes otomatis untuk level 10 (async). Jangan diubah."""

import asyncio
import inspect
import time


def _kali_dua(m):
    assert inspect.iscoroutinefunction(m.kali_dua_async), "harus async def"
    assert asyncio.run(m.kali_dua_async(5)) == 10
    assert asyncio.run(m.kali_dua_async(0)) == 0


def _kumpulkan(m):
    assert inspect.iscoroutinefunction(m.kumpulkan), "harus async def"
    assert asyncio.run(m.kumpulkan([1, 2, 3])) == [1, 2, 3]
    assert asyncio.run(m.kumpulkan([])) == []
    mulai = time.perf_counter()
    hasil = asyncio.run(m.kumpulkan([1, 2, 3, 4], 0.2))
    lama = time.perf_counter() - mulai
    assert hasil == [1, 2, 3, 4]
    assert lama < 0.6, f"terlalu lama ({lama:.2f} detik); harusnya jalan bersamaan"


def _dengan_batas(m):
    assert inspect.iscoroutinefunction(m.jalankan_dengan_batas), "harus async def"
    assert asyncio.run(m.jalankan_dengan_batas(0, 1)) == "selesai"
    assert asyncio.run(m.jalankan_dengan_batas(0.02, 1)) == "selesai"
    mulai = time.perf_counter()
    assert asyncio.run(m.jalankan_dengan_batas(0.5, 0.05)) == "timeout"
    lama = time.perf_counter() - mulai
    assert lama < 0.3, f"timeout tidak menghentikan tugas ({lama:.2f} detik)"


def _jumlah_bertahap(m):
    assert inspect.iscoroutinefunction(m.jumlah_bertahap), "harus async def"
    assert asyncio.run(m.jumlah_bertahap(4)) == 10
    assert asyncio.run(m.jumlah_bertahap(1)) == 1
    assert asyncio.run(m.jumlah_bertahap(0)) == 0
    assert asyncio.run(m.jumlah_bertahap(-3)) == 0


DAFTAR = [
    ("1. kali_dua_async", _kali_dua),
    ("2. kumpulkan (asyncio.gather)", _kumpulkan),
    ("3. jalankan_dengan_batas (timeout)", _dengan_batas),
    ("4. jumlah_bertahap (await di loop)", _jumlah_bertahap),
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
