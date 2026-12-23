r"""Level 08 - Pydantic (validasi data dengan model)

Materi: BaseModel, Field (min_length, max_length, ge, le, gt), nested model, method,
validasi dan serialisasi JSON.

Cara pakai:
1. Lengkapi setiap model/fungsi yang ada TODO di bawah ini.
2. Jalankan dari folder D:\BelajarPython:
       .\.venv\Scripts\python.exe jalankan.py 08_pydantic
3. Perbaiki sampai semua tes LULUS.
4. Baru lihat jawaban.py kalau sudah mentok.

Contoh import: from pydantic import BaseModel, Field, ValidationError
"""

from pydantic import BaseModel, Field


class Siswa(BaseModel):
    """Model data siswa:
    - nama: teks, panjang 1 sampai 50
    - umur: bilangan bulat 5 sampai 100
    - kelas: teks, default "X"

    Contoh:
        s = Siswa(nama="Ani", umur=15) ; s.kelas -> "X"
        Siswa(nama="", umur=15) -> ValidationError
        Siswa(nama="Ani", umur=3) -> ValidationError
    """

    # TODO: tulis field-nya di sini (pakai Field(...) untuk batasannya)
    pass


class Produk(BaseModel):
    """Model produk:
    - nama: teks, panjang 1 sampai 100
    - harga: angka (bulat/desimal), harus lebih dari 0
    - stok: bilangan bulat, minimal 0

    Contoh:
        p = Produk(nama="Pensil", harga=2500, stok=2) ; p.harga -> 2500.0
        Produk(nama="Pensil", harga=0, stok=2) -> ValidationError
        Produk(nama="Pensil", harga=1000, stok=-1) -> ValidationError
    """

    # TODO
    pass


class Pesanan(BaseModel):
    """Model pesanan:
    - pembeli: teks, minimal 1 huruf
    - items: list Produk, minimal 1 barang
    - method total(self): jumlah (harga * stok) dari semua item, dibulatkan 2 desimal

    Contoh:
        p = Produk(nama="Pensil", harga=2500.0, stok=2)
        Pesanan(pembeli="Ani", items=[p]).total() -> 5000.0
        Pesanan(pembeli="Ani", items=[]) -> ValidationError
    """

    # TODO: tulis field dan method total
    pass


def validasi_produk(data):
    """data: dict mentah. Kembalikan objek Produk yang sudah divalidasi.
    Kalau tidak valid, biarkan pydantic.ValidationError muncul (jangan ditangkap).

    Contoh: validasi_produk({"nama": "Pensil", "harga": 2500, "stok": 2}).harga -> 2500.0
    """
    # TODO
    raise NotImplementedError


def produk_ke_json(produk):
    """produk: objek Produk. Kembalikan teks JSON (str) berisi nama, harga, stok.

    Contoh: teks = produk_ke_json(p)
            Produk.model_validate_json(teks) == p
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
