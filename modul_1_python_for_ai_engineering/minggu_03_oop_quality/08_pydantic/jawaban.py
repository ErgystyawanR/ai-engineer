r"""Level 08 - Pydantic (kunci jawaban)

Jalankan (dari D:\BelajarPython): .\.venv\Scripts\python.exe jalankan.py 08_pydantic kunci
"""

from pydantic import BaseModel, Field


class Siswa(BaseModel):
    nama: str = Field(min_length=1, max_length=50)
    umur: int = Field(ge=5, le=100)
    kelas: str = "X"


class Produk(BaseModel):
    nama: str = Field(min_length=1, max_length=100)
    harga: float = Field(gt=0)
    stok: int = Field(ge=0)


class Pesanan(BaseModel):
    pembeli: str = Field(min_length=1)
    items: list[Produk] = Field(min_length=1)

    def total(self) -> float:
        return round(sum(item.harga * item.stok for item in self.items), 2)


def validasi_produk(data):
    return Produk.model_validate(data)


def produk_ke_json(produk):
    return produk.model_dump_json()


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
