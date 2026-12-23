r"""Level 03 - Fungsi (argumen, *args/**kwargs, lambda, closure, error, rekursi)

Cara pakai:
1. Isi setiap fungsi yang ada TODO di bawah ini (ganti baris raise NotImplementedError).
2. Jalankan dari folder D:\BelajarPython:
       .\.venv\Scripts\python.exe jalankan.py 03_fungsi
3. Perbaiki sampai semua tes LULUS.
4. Baru lihat jawaban.py kalau sudah mentok.
"""


def salam(nama="Dunia"):
    """Kembalikan "Halo, <nama>!". Kalau tidak diberi argumen, pakai "Dunia".

    Contoh: salam() -> "Halo, Dunia!" ; salam("Ani") -> "Halo, Ani!"
    """
    # TODO
    raise NotImplementedError


def jumlah_semua(*angka):
    """Kembalikan jumlah semua angka yang diberikan. Tanpa argumen -> 0.

    Contoh: jumlah_semua(1, 2, 3) -> 6
    """
    # TODO
    raise NotImplementedError


def buat_profil(**data):
    """Kembalikan teks "kunci=nilai" dipisah koma, urut sesuai pemberian.
    Tanpa argumen -> "".

    Contoh: buat_profil(nama="Budi", umur=20) -> "nama=Budi, umur=20"
    """
    # TODO
    raise NotImplementedError


def terapkan(fungsi, daftar):
    """Kembalikan list baru berisi fungsi(x) untuk tiap x di daftar.

    Contoh: terapkan(lambda x: x * 2, [1, 2, 3]) -> [2, 4, 6]
    """
    # TODO
    raise NotImplementedError


def buat_penghitung():
    """Kembalikan sebuah fungsi penghitung. Tiap kali dipanggil, hasilnya naik 1 mulai dari 1.

    Contoh:
        hitung = buat_penghitung()
        hitung() -> 1
        hitung() -> 2
    Dua penghitung yang berbeda punya hitungan sendiri-sendiri.
    """
    # TODO
    raise NotImplementedError


def bagi_aman(a, b):
    """Kembalikan hasil a / b. Kalau b == 0 atau a/b bukan angka, kembalikan None.

    Contoh: bagi_aman(10, 2) -> 5.0 ; bagi_aman(1, 0) -> None ; bagi_aman("a", 2) -> None
    """
    # TODO
    raise NotImplementedError


def ke_int(teks, bawaan=0):
    """Ubah teks jadi int. Kalau gagal, kembalikan bawaan.

    Contoh: ke_int("42") -> 42 ; ke_int("abc") -> 0 ; ke_int("abc", -1) -> -1
    """
    # TODO
    raise NotImplementedError


def faktorial_rekursif(n):
    """Sama seperti faktorial (0! = 1), tapi WAJIB pakai rekursi:
    fungsi ini memanggil dirinya sendiri.

    Contoh: faktorial_rekursif(5) -> 120
    """
    # TODO
    raise NotImplementedError


def urutkan_skor(siswa):
    """siswa: dict {nama: skor}. Kembalikan list pasangan (nama, skor),
    diurutkan dari skor terbesar; kalau skor sama, urut nama A-Z.

    Contoh: urutkan_skor({"Budi": 80, "Ani": 80, "Citra": 90})
            -> [("Citra", 90), ("Ani", 80), ("Budi", 80)]
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
