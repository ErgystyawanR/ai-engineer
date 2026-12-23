r"""Level 05 - Modul, Paket, dan Library Bawaan

Materi: import modul sendiri, modul bawaan Python (math, random, datetime), venv.

Cara pakai:
1. Isi setiap fungsi yang ada TODO di bawah ini (ganti baris raise NotImplementedError).
2. Jalankan dari folder D:\BelajarPython:
       .\.venv\Scripts\python.exe jalankan.py 05_modul_paket
3. Perbaiki sampai semua tes LULUS.
4. Baru lihat jawaban.py kalau sudah mentok.

Catatan: impor modul di bagian atas file (setelah docstring), contoh:
    import math
"""


def luas_lingkaran(r):
    """Kembalikan luas lingkaran dengan jari-jari r, dibulatkan 2 angka di belakang koma.
    WAJIB pakai konstanta pi dari modul bawaan `math`.

    Contoh: luas_lingkaran(1) -> 3.14
    """
    # TODO
    raise NotImplementedError


def nama_hari(tanggal):
    """tanggal: teks format "YYYY-MM-DD", contoh "2026-12-23".
    Kembalikan nama hari dalam bahasa Indonesia: "Senin", "Selasa", "Rabu", "Kamis",
    "Jumat", "Sabtu", "Minggu". Pakai modul bawaan `datetime`.

    Contoh: nama_hari("2026-12-23") -> "Rabu"
    """
    # TODO
    raise NotImplementedError


def pilih_acak(daftar, seed):
    """Kembalikan satu elemen acak dari daftar.
    WAJIB memakai random.Random(seed).choice(daftar) supaya hasilnya selalu sama untuk seed yang sama.

    Contoh: pilih_acak(["batu", "gunting", "kertas"], 42)
    """
    # TODO
    raise NotImplementedError


def kali_tiga(a, b, c):
    """Kembalikan a * b * c dengan memanggil fungsi kali(a, b) dari modul `bantuan_ku`.

    File `bantuan_ku.py` di folder ini adalah modul buatan sendiri (boleh kamu buka).
    Isinya:
        def kali(a, b):
            return a * b
    Tugasmu: import bantuan_ku di bagian atas latihan.py, lalu panggil bantuan_ku.kali(a, b) * c.

    Contoh: kali_tiga(2, 3, 4) -> 24
    """
    # TODO
    raise NotImplementedError


def selisih_hari(awal, akhir):
    """awal dan akhir: teks tanggal "YYYY-MM-DD".
    Kembalikan banyak hari dari awal ke akhir (akhir - awal).
    Kalau akhir lebih awal dari awal, hasilnya negatif. Pakai modul `datetime`.

    Contoh: selisih_hari("2026-01-01", "2026-01-31") -> 30
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
