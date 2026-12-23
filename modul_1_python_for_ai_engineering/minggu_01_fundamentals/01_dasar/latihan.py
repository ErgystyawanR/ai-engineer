r"""Level 01 - Dasar Python

Cara pakai:
1. Isi setiap fungsi yang ada TODO di bawah ini (ganti baris raise NotImplementedError).
2. Jalankan dari folder D:\BelajarPython:
       .\.venv\Scripts\python.exe jalankan.py 01_dasar
3. Perbaiki sampai semua tes LULUS.
4. Baru lihat jawaban.py kalau sudah mentok.
"""


def sapa(nama):
    """Kembalikan sapaan "Halo, <nama>!".

    Contoh: sapa("Budi") -> "Halo, Budi!"
    """
    # TODO: tulis kode di sini
    raise NotImplementedError


def luas_persegi_panjang(panjang, lebar):
    """Kembalikan luas persegi panjang: panjang * lebar.

    Contoh: luas_persegi_panjang(3, 4) -> 12
    """
    # TODO
    raise NotImplementedError


def ganjil_atau_genap(angka):
    """Kembalikan "genap" kalau angka habis dibagi 2, selain itu "ganjil".

    Berlaku juga untuk 0 (genap) dan bilangan negatif (-3 -> "ganjil").
    """
    # TODO
    raise NotImplementedError


def jumlah_sampai(n):
    """Kembalikan 1 + 2 + ... + n. Kalau n <= 0, kembalikan 0.

    Contoh: jumlah_sampai(4) -> 10
    """
    # TODO
    raise NotImplementedError


def faktorial(n):
    """Kembalikan n! = 1 * 2 * ... * n. Ingat: 0! = 1.

    Contoh: faktorial(5) -> 120
    """
    # TODO
    raise NotImplementedError


def balik_teks(teks):
    """Kembalikan teks dengan urutan karakter terbalik.

    Contoh: balik_teks("python") -> "nohtyp"
    """
    # TODO
    raise NotImplementedError


def hitung_vokal(teks):
    """Hitung banyak huruf vokal a, i, u, e, o (huruf besar/kecil dianggap sama).

    Contoh: hitung_vokal("Belajar Python") -> 4
    """
    # TODO
    raise NotImplementedError


def nilai_huruf(nilai):
    """Ubah nilai angka 0-100 jadi huruf.

    >= 85 -> "A", >= 75 -> "B", >= 65 -> "C", >= 55 -> "D", selain itu "E".
    Kalau nilai < 0 atau > 100, kembalikan "tidak valid".
    """
    # TODO
    raise NotImplementedError


def fizzbuzz(n):
    """Kembalikan list untuk angka 1 sampai n.

    Kelipatan 3 -> "Fizz", kelipatan 5 -> "Buzz", kelipatan 3 dan 5 -> "FizzBuzz",
    selain itu angka itu dalam bentuk teks.

    Contoh: fizzbuzz(5) -> ["1", "2", "Fizz", "4", "Buzz"]
    """
    # TODO
    raise NotImplementedError


def tabel_kali(n):
    """Kembalikan list berisi 10 teks tabel perkalian n.

    Contoh untuk n=2: ["2 x 1 = 2", "2 x 2 = 4", ..., "2 x 10 = 20"]
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
