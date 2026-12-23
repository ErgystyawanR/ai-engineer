r"""Level 07 - Exception dan Type Hints

Materi: raise, error bawaan (ValueError, TypeError), exception buatan sendiri, type hints.

Cara pakai:
1. Isi setiap fungsi yang ada TODO di bawah ini (ganti baris raise NotImplementedError).
2. Jalankan dari folder D:\BelajarPython:
       .\.venv\Scripts\python.exe jalankan.py 07_exception_type_hints
3. Perbaiki sampai semua tes LULUS.
4. Baru lihat jawaban.py kalau sudah mentok.
"""


def validasi_umur(umur):
    """Kalau umur < 0 atau umur > 150: raise ValueError (pesan bebas).
    Selain itu kembalikan umur apa adanya.

    Contoh: validasi_umur(20) -> 20 ; validasi_umur(-1) -> ValueError
    """
    # TODO
    raise NotImplementedError


def ulang_teks(teks, kali):
    """Kembalikan teks diulang sebanyak kali.

    - Kalau teks bukan str ATAU kali bukan int: raise TypeError
    - Kalau kali < 0: raise ValueError
    - Selain itu: kembalikan teks * kali

    Contoh: ulang_teks("ha", 3) -> "hahaha" ; ulang_teks("ha", 0) -> ""
    """
    # TODO
    raise NotImplementedError


class SaldoKurang(Exception):
    """Exception buatan sendiri, tanda saldo tidak cukup. (Sudah jadi, jangan diubah.)"""


def tarik(saldo, jumlah):
    """- Kalau jumlah < 0: raise ValueError
    - Kalau jumlah > saldo: raise SaldoKurang
    - Selain itu: kembalikan saldo - jumlah

    Contoh: tarik(5000, 2000) -> 3000 ; tarik(1000, 5000) -> SaldoKurang
    """
    # TODO
    raise NotImplementedError


def hitung_total(harga, diskon=0.0):
    """Lengkapi type hint-nya: harga -> list[int], diskon -> float, hasil -> float.
    Contoh penulisan: def hitung_total(harga: list[int], diskon: float = 0.0) -> float

    Kembalikan total harga setelah diskon, dibulatkan 2 angka di belakang koma.
    diskon dalam persen (10 artinya 10%).

    Contoh: hitung_total([10000, 20000], 10) -> 27000.0 ; hitung_total([5000]) -> 5000.0
    """
    # TODO
    raise NotImplementedError


def cari_nama(nama, kata):
    """Lengkapi type hint-nya: nama -> list[str], kata -> str, hasil -> list[str].

    Kembalikan list nama yang mengandung kata (tanpa peduli huruf besar/kecil),
    urutan tetap.
    Contoh: cari_nama(["Ani", "Budi", "Andi"], "an") -> ["Ani", "Andi"]
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
