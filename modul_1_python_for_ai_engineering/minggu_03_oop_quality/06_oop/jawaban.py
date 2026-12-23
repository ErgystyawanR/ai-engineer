r"""Level 06 - OOP (kunci jawaban)

Jalankan (dari D:\BelajarPython): .\.venv\Scripts\python.exe jalankan.py 06_oop kunci
"""


class Buku:
    def __init__(self, judul, penulis, halaman=100):
        self.judul = judul
        self.penulis = penulis
        self.halaman = halaman

    def ringkas(self):
        return f"{self.judul} - {self.penulis} ({self.halaman} halaman)"


class RekeningBank:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def setor(self, jumlah):
        self.saldo += jumlah
        return self.saldo

    def tarik(self, jumlah):
        if jumlah > self.saldo:
            return False
        self.saldo -= jumlah
        return True


class Hewan:
    def __init__(self, nama):
        self.nama = nama

    def suara(self):
        return "..."

    def perkenalan(self):
        return f"{self.nama} bersuara {self.suara()}"


class Kucing(Hewan):
    def __init__(self, nama):
        super().__init__(nama)

    def suara(self):
        return "Meong"


class Keranjang:
    def __init__(self):
        self.barang = []

    def tambah(self, nama, harga):
        self.barang.append((nama, harga))

    def total(self):
        return sum(harga for nama, harga in self.barang)

    def __len__(self):
        return len(self.barang)


class Suhu:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    @classmethod
    def dari_fahrenheit(cls, fahrenheit):
        return cls((fahrenheit - 32) * 5 / 9)


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
