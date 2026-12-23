r"""Level 10 - Async / Await (kunci jawaban)

Jalankan (dari D:\BelajarPython): .\.venv\Scripts\python.exe jalankan.py 10_async kunci
"""

import asyncio


async def tunda(nilai, detik=0):
    await asyncio.sleep(detik)
    return nilai


async def kali_dua_async(n):
    await asyncio.sleep(0)
    return n * 2


async def kumpulkan(daftar, detik=0):
    return list(await asyncio.gather(*(tunda(x, detik) for x in daftar)))


async def jalankan_dengan_batas(detik, batas):
    try:
        return await asyncio.wait_for(tunda("selesai", detik), timeout=batas)
    except asyncio.TimeoutError:
        return "timeout"


async def jumlah_bertahap(n):
    total = 0
    for i in range(1, n + 1):
        total += await tunda(i)
    return total


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
