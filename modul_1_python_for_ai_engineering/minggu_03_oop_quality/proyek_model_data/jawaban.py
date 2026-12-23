r"""Proyek Minggu 3 - Katalog Barang (kunci jawaban)

Jalankan (dari D:\BelajarPython): .\.venv\Scripts\python.exe jalankan.py proyek_model_data kunci
"""

import json
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError


class Barang(BaseModel):
    kode: str = Field(pattern=r"^[A-Z]{2}-\d{3}$")
    nama: str = Field(min_length=1, max_length=60)
    harga: float = Field(gt=0)
    jumlah: int = Field(ge=0)
    diskon: float = Field(default=0.0, ge=0, le=100)

    def harga_akhir(self):
        return round(self.harga * (1 - self.diskon / 100), 2)


def validasi_baris(data):
    valid = []
    error = []
    for nomor, baris in enumerate(data, start=1):
        try:
            valid.append(Barang.model_validate(baris))
        except ValidationError as e:
            error.append({"baris": nomor, "alasan": str(e)})
    return valid, error


def ringkasan(barang):
    return {
        "jumlah_jenis": len(barang),
        "total_stok": sum(b.jumlah for b in barang),
        "nilai_katalog": round(
            sum(b.harga_akhir() * b.jumlah for b in barang), 2
        ),
    }


def simpan_katalog(path, barang):
    data = [b.model_dump() for b in barang]
    Path(path).write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def muat_katalog(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []
    return [Barang.model_validate(baris) for baris in data]


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
