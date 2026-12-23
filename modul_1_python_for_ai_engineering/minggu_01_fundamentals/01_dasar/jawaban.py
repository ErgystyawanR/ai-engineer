r"""Level 01 - Dasar Python (kunci jawaban)

Jalankan: .\.venv\Scripts\python.exe jalankan.py 01_dasar kunci
"""


def sapa(nama):
    return f"Halo, {nama}!"


def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar


def ganjil_atau_genap(angka):
    if angka % 2 == 0:
        return "genap"
    return "ganjil"


def jumlah_sampai(n):
    total = 0
    for angka in range(1, n + 1):
        total += angka
    return total


def faktorial(n):
    hasil = 1
    for angka in range(2, n + 1):
        hasil *= angka
    return hasil


def balik_teks(teks):
    return teks[::-1]


def hitung_vokal(teks):
    jumlah = 0
    for huruf in teks.lower():
        if huruf in "aiueo":
            jumlah += 1
    return jumlah


def nilai_huruf(nilai):
    if nilai < 0 or nilai > 100:
        return "tidak valid"
    if nilai >= 85:
        return "A"
    if nilai >= 75:
        return "B"
    if nilai >= 65:
        return "C"
    if nilai >= 55:
        return "D"
    return "E"


def fizzbuzz(n):
    hasil = []
    for angka in range(1, n + 1):
        if angka % 15 == 0:
            hasil.append("FizzBuzz")
        elif angka % 3 == 0:
            hasil.append("Fizz")
        elif angka % 5 == 0:
            hasil.append("Buzz")
        else:
            hasil.append(str(angka))
    return hasil


def tabel_kali(n):
    return [f"{n} x {i} = {n * i}" for i in range(1, 11)]


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
