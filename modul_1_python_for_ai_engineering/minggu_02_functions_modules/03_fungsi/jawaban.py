r"""Level 03 - Fungsi (kunci jawaban)

Jalankan: .\.venv\Scripts\python.exe jalankan.py 03_fungsi kunci
"""


def salam(nama="Dunia"):
    return f"Halo, {nama}!"


def jumlah_semua(*angka):
    return sum(angka)


def buat_profil(**data):
    return ", ".join(f"{kunci}={nilai}" for kunci, nilai in data.items())


def terapkan(fungsi, daftar):
    return [fungsi(x) for x in daftar]


def buat_penghitung():
    angka = 0

    def naik():
        nonlocal angka
        angka += 1
        return angka

    return naik


def bagi_aman(a, b):
    try:
        return a / b
    except (ZeroDivisionError, TypeError):
        return None


def ke_int(teks, bawaan=0):
    try:
        return int(teks)
    except ValueError:
        return bawaan


def faktorial_rekursif(n):
    if n <= 1:
        return 1
    return n * faktorial_rekursif(n - 1)


def urutkan_skor(siswa):
    return sorted(siswa.items(), key=lambda item: (-item[1], item[0]))


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
