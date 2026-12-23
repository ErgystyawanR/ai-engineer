r"""Level 02 - Struktur Data (kunci jawaban)

Jalankan: .\.venv\Scripts\python.exe jalankan.py 02_struktur_data kunci
"""


def rata_rata(angka):
    if not angka:
        return None
    return sum(angka) / len(angka)


def unik(daftar):
    return list(dict.fromkeys(daftar))


def urutkan_nama(nama):
    return sorted(nama, key=str.lower)


def nilai_tertinggi(siswa):
    if not siswa:
        return None
    return max(siswa, key=siswa.get)


def gabung_dict(a, b):
    return {**a, **b}


def kuadrat_genap(angka):
    return [x * x for x in angka if x % 2 == 0]


def hitung_kata(kalimat):
    hasil = {}
    for kata in kalimat.lower().split():
        hasil[kata] = hasil.get(kata, 0) + 1
    return hasil


def transpose(matriks):
    return [list(kolom) for kolom in zip(*matriks)]


def cari_duplikat(daftar):
    hasil = []
    for nilai in daftar:
        if daftar.count(nilai) > 1 and nilai not in hasil:
            hasil.append(nilai)
    return hasil


def kelompokkan_lulus(siswa, kkm):
    hasil = {"lulus": [], "tidak lulus": []}
    for nama, skor in siswa.items():
        if skor >= kkm:
            hasil["lulus"].append(nama)
        else:
            hasil["tidak lulus"].append(nama)
    return hasil


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
