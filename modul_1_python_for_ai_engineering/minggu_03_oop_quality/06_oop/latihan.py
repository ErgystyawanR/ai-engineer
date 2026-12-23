r"""Level 06 - OOP (class, atribut, method, inheritance, dunder, property)

Materi: class, __init__, atribut, method, inheritance + super(), __len__, @property, @classmethod.

Cara pakai:
1. Lengkapi setiap class yang ada TODO di bawah ini.
2. Jalankan dari folder D:\BelajarPython:
       .\.venv\Scripts\python.exe jalankan.py 06_oop
3. Perbaiki sampai semua tes LULUS.
4. Baru lihat jawaban.py kalau sudah mentok.
"""


class Buku:
    """class Buku:
    - __init__(self, judul, penulis, halaman=100): simpan ketiganya sebagai atribut
    - ringkas(self) -> "Judul - Penulis (N halaman)"

    Contoh:
        b = Buku("Laskar Pelangi", "Andrea Hirata", 529)
        b.ringkas() -> "Laskar Pelangi - Andrea Hirata (529 halaman)"
        Buku("Buku Tipis", "Ani").halaman -> 100
    """

    def __init__(self, judul, penulis, halaman=100):
        # TODO
        raise NotImplementedError

    def ringkas(self):
        # TODO
        raise NotImplementedError


class RekeningBank:
    """class RekeningBank:
    - __init__(self, saldo=0): atribut saldo
    - setor(self, jumlah): saldo bertambah, kembalikan saldo baru
    - tarik(self, jumlah): kalau saldo cukup -> saldo berkurang, kembalikan True.
      kalau saldo kurang -> saldo tidak berubah, kembalikan False.

    Contoh:
        r = RekeningBank()
        r.setor(50000) -> 50000
        r.tarik(20000) -> True ; r.saldo -> 30000
        r.tarik(99999) -> False ; r.saldo -> 30000
    """

    def __init__(self, saldo=0):
        # TODO
        raise NotImplementedError

    def setor(self, jumlah):
        # TODO
        raise NotImplementedError

    def tarik(self, jumlah):
        # TODO
        raise NotImplementedError


class Hewan:
    """class Hewan:
    - __init__(self, nama): atribut nama
    - suara(self): kembalikan teks bebas, contoh "..."
    - perkenalan(self): kembalikan f"{self.nama} bersuara {self.suara()}"
    """

    def __init__(self, nama):
        # TODO
        raise NotImplementedError

    def suara(self):
        # TODO
        raise NotImplementedError

    def perkenalan(self):
        # TODO
        raise NotImplementedError


class Kucing(Hewan):
    """class Kucing(Hewan):
    - __init__(self, nama): panggil super().__init__(nama)
    - suara(self): kembalikan "Meong"
    """

    def __init__(self, nama):
        # TODO
        raise NotImplementedError

    def suara(self):
        # TODO
        raise NotImplementedError


class Keranjang:
    """class Keranjang:
    - __init__(self): keranjang kosong
    - tambah(self, nama, harga): simpan barang (nama dan harga)
    - total(self): jumlah semua harga (0 kalau kosong)
    - __len__(self): banyak barang, supaya len(keranjang) jalan

    Contoh:
        k = Keranjang()
        k.tambah("Apel", 2000)
        k.tambah("Roti", 3000)
        len(k) -> 2 ; k.total() -> 5000
    """

    def __init__(self):
        # TODO
        raise NotImplementedError

    def tambah(self, nama, harga):
        # TODO
        raise NotImplementedError

    def total(self):
        # TODO
        raise NotImplementedError

    def __len__(self):
        # TODO
        raise NotImplementedError


class Suhu:
    """class Suhu:
    - __init__(self, celsius): atribut celsius
    - @property fahrenheit(self): celsius * 9 / 5 + 32
    - @classmethod dari_fahrenheit(cls, fahrenheit): kembalikan Suhu baru
      dengan celsius = (fahrenheit - 32) * 5 / 9

    Contoh:
        s = Suhu(100) ; s.fahrenheit -> 212.0
        Suhu.dari_fahrenheit(32).celsius -> 0.0
        s.fahrenheit = 50 -> AttributeError (fahrenheit hanya punya getter)
    """

    def __init__(self, celsius):
        # TODO
        raise NotImplementedError

    def fahrenheit(self):
        # TODO: jadikan @property, lalu kembalikan celsius * 9 / 5 + 32
        raise NotImplementedError

    def dari_fahrenheit(cls, fahrenheit):
        # TODO: jadikan @classmethod, lalu kembalikan Suhu baru
        raise NotImplementedError


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
