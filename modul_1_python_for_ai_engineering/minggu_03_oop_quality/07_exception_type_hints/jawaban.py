r"""Level 07 - Exception dan Type Hints (kunci jawaban)

Jalankan (dari D:\BelajarPython): .\.venv\Scripts\python.exe jalankan.py 07_exception_type_hints kunci
"""


def validasi_umur(umur):
    if umur < 0 or umur > 150:
        raise ValueError(f"umur tidak masuk akal: {umur}")
    return umur


def ulang_teks(teks, kali):
    if not isinstance(teks, str) or not isinstance(kali, int):
        raise TypeError("teks harus str dan kali harus int")
    if kali < 0:
        raise ValueError("kali tidak boleh negatif")
    return teks * kali


class SaldoKurang(Exception):
    """Exception buatan sendiri, tanda saldo tidak cukup."""


def tarik(saldo, jumlah):
    if jumlah < 0:
        raise ValueError("jumlah tidak boleh negatif")
    if jumlah > saldo:
        raise SaldoKurang(f"saldo {saldo} kurang dari {jumlah}")
    return saldo - jumlah


def hitung_total(harga: list[int], diskon: float = 0.0) -> float:
    return round(sum(harga) * (1 - diskon / 100), 2)


def cari_nama(nama: list[str], kata: str) -> list[str]:
    kata = kata.lower()
    return [n for n in nama if kata in n.lower()]


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
