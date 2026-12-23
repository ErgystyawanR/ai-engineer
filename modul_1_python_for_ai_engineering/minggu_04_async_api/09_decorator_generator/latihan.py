r"""Level 09 - Decorator dan Generator

Materi: generator (yield), generator expression, decorator, decorator dengan argumen,
functools.wraps.

Cara pakai:
1. Isi semua TODO di bawah ini.
2. Jalankan dari folder D:\BelajarPython:
       .\.venv\Scripts\python.exe jalankan.py 09_decorator_generator
3. Perbaiki sampai semua tes LULUS.
4. Baru lihat jawaban.py kalau sudah mentok.
"""

import functools


def hitung_mundur(n):
    """Generator yang menghasilkan angka n, n-1, ..., 1 (pakai yield).
    Contoh: list(hitung_mundur(3)) -> [3, 2, 1] ; list(hitung_mundur(0)) -> []
    """
    # TODO: pakai loop + yield
    raise NotImplementedError
    yield  # penanda generator; biarkan baris ini


def potong_batch(daftar, ukuran):
    """Generator yang memotong daftar jadi potongan sepanjang ukuran (pakai yield).
    Contoh: list(potong_batch([1, 2, 3, 4, 5], 2)) -> [[1, 2], [3, 4], [5]]
            list(potong_batch([], 2)) -> []
    """
    # TODO
    raise NotImplementedError
    yield  # penanda generator; biarkan baris ini


def jumlah_kuadrat(n):
    """Kembalikan 1^2 + 2^2 + ... + n^2 memakai generator expression di dalam sum(...).
    Contoh: jumlah_kuadrat(3) -> 14 ; jumlah_kuadrat(0) -> 0
    """
    # TODO
    raise NotImplementedError


def hitung_panggilan(fungsi):
    """Decorator: bungkus fungsi supaya punya atribut .panggilan berisi jumlah
    berapa kali fungsi itu dipanggil (mulai dari 0). Hasil kembalian fungsi asli
    tetap sama, dan nama fungsi (__name__) tetap terjaga (pakai functools.wraps).

    Contoh:
        @hitung_panggilan
        def halo():
            return "halo"
        halo()          # -> "halo"
        halo()          # -> "halo"
        halo.panggilan  # -> 2
    """
    # TODO
    raise NotImplementedError


def ulang(kali):
    """Decorator dengan argumen: fungsi yang dihias, kalau dipanggil, dijalankan
    sebanyak kali dan menghasilkan list berisi semua hasilnya.
    Nama fungsi tetap terjaga (pakai functools.wraps).

    Contoh:
        @ulang(3)
        def sapa():
            return "hi"
        sapa() -> ["hi", "hi", "hi"]
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
