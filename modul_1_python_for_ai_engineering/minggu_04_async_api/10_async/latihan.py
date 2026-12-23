r"""Level 10 - Async / Await (asyncio)

Materi: async def, await, asyncio.sleep, asyncio.gather, asyncio.wait_for, asyncio.run.

Cara pakai:
1. Isi semua TODO. Fungsi async tetap ditulis dengan `async def`.
2. Jalankan dari folder D:\BelajarPython:
       .\.venv\Scripts\python.exe jalankan.py 10_async
3. Perbaiki sampai semua tes LULUS.
4. Baru lihat jawaban.py kalau sudah mentok.

Tes memanggil fungsi async-mu dengan asyncio.run(...).
"""

import asyncio


async def tunda(nilai, detik=0):
    """Helper (sudah jadi, jangan diubah): tunggu 'detik' detik lalu kembalikan nilai."""
    await asyncio.sleep(detik)
    return nilai


async def kali_dua_async(n):
    """Tunggu sebentar dengan `await asyncio.sleep(0)`, lalu kembalikan n * 2.

    Contoh: asyncio.run(kali_dua_async(5)) -> 10
    """
    # TODO
    raise NotImplementedError


async def kumpulkan(daftar, detik=0):
    """Jalankan tunda(x, detik) untuk semua x di daftar SECARA BERSAMAAN memakai
    asyncio.gather, lalu kembalikan list hasilnya dengan urutan sama seperti daftar.

    Contoh: asyncio.run(kumpulkan([1, 2, 3])) -> [1, 2, 3]
    """
    # TODO
    raise NotImplementedError


async def jalankan_dengan_batas(detik, batas):
    """Jalankan tunda("selesai", detik) dengan batas waktu 'batas' detik memakai
    asyncio.wait_for.
    - Selesai tepat waktu -> kembalikan "selesai"
    - Melewati batas -> kembalikan "timeout"

    Contoh: asyncio.run(jalankan_dengan_batas(0, 1)) -> "selesai"
            asyncio.run(jalankan_dengan_batas(0.5, 0.05)) -> "timeout"
    """
    # TODO
    raise NotImplementedError


async def jumlah_bertahap(n):
    """Jumlahkan 1 + 2 + ... + n dengan loop dan `await tunda(i)` untuk tiap angka.
    n <= 0 -> 0.

    Contoh: asyncio.run(jumlah_bertahap(4)) -> 10
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
