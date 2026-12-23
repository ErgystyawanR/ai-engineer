r"""Level 09 - Decorator dan Generator (kunci jawaban)

Jalankan (dari D:\BelajarPython): .\.venv\Scripts\python.exe jalankan.py 09_decorator_generator kunci
"""

import functools


def hitung_mundur(n):
    while n >= 1:
        yield n
        n -= 1


def potong_batch(daftar, ukuran):
    for awal in range(0, len(daftar), ukuran):
        yield daftar[awal : awal + ukuran]


def jumlah_kuadrat(n):
    return sum(x * x for x in range(1, n + 1))


def hitung_panggilan(fungsi):
    @functools.wraps(fungsi)
    def bungkus(*args, **kwargs):
        bungkus.panggilan += 1
        return fungsi(*args, **kwargs)

    bungkus.panggilan = 0
    return bungkus


def ulang(kali):
    def dekorator(fungsi):
        @functools.wraps(fungsi)
        def bungkus(*args, **kwargs):
            return [fungsi(*args, **kwargs) for _ in range(kali)]

        return bungkus

    return dekorator


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
