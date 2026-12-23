r"""Proyek Minggu 3 - Model Data Tervalidasi: Katalog Barang

Deliverable minggu 3 di roadmap: "Model data tervalidasi".
Kamu menerima data mentah (list of dict, misalnya hasil baca JSON/CSV), lalu
memvalidasinya dengan Pydantic, membuat ringkasan, dan menyimpannya.

Aturan satu barang:
- kode: teks dengan pola 2 huruf besar, tanda hubung, 3 angka. Contoh: "AB-123"
- nama: teks panjang 1 sampai 60
- harga: angka lebih dari 0
- jumlah: bilangan bulat minimal 0
- diskon: angka 0 sampai 100 (persen), default 0.0

Cara pakai:
1. Isi semua TODO di bawah ini.
2. Jalankan dari D:\BelajarPython:
       .\.venv\Scripts\python.exe jalankan.py proyek_model_data
3. Perbaiki sampai semua tes LULUS.
4. Baru lihat jawaban.py kalau sudah mentok.
"""

import json
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError


class Barang(BaseModel):
    """Model satu barang sesuai aturan di atas.

    Contoh:
        b = Barang(kode="AB-123", nama="Pensil", harga=2500, jumlah=4)
        b.diskon -> 0.0
        Barang(kode="salah", nama="Pensil", harga=2500, jumlah=4) -> ValidationError
    """

    # TODO: tulis field-nya di sini (pakai Field untuk batasan; pola kode pakai pattern=...)
    pass

    def harga_akhir(self):
        """Kembalikan harga setelah diskon, dibulatkan 2 angka di belakang koma.

        Contoh: harga=2500, diskon=10 -> 2250.0
        """
        # TODO
        raise NotImplementedError


def validasi_baris(data):
    """data: list of dict mentah. Validasi tiap baris menjadi Barang.
    Kembalikan pasangan (daftar_valid, daftar_error):
    - daftar_valid: list of Barang untuk baris yang valid (urutan tetap)
    - daftar_error: list of dict {"baris": nomor_baris, "alasan": teks alasan},
      nomor_baris mulai dari 1.

    Contoh:
        validasi_baris([
            {"kode": "AB-123", "nama": "Pensil", "harga": 2500, "jumlah": 4},
            {"kode": "salah", "nama": "Rusak", "harga": 2500, "jumlah": 1},
        ])
        -> ([Barang(kode="AB-123", ...)], [{"baris": 2, "alasan": "..."}])
    """
    # TODO
    raise NotImplementedError


def ringkasan(barang):
    """barang: list of Barang. Kembalikan dict:
    - "jumlah_jenis": banyak barang
    - "total_stok": jumlah semua field jumlah
    - "nilai_katalog": total (harga_akhir * jumlah) semua barang, dibulatkan 2 desimal

    Contoh: [] -> {"jumlah_jenis": 0, "total_stok": 0, "nilai_katalog": 0.0}
    """
    # TODO
    raise NotImplementedError


def simpan_katalog(path, barang):
    """Simpan list Barang ke file JSON di path (isi file: list of dict)."""
    # TODO
    raise NotImplementedError


def muat_katalog(path):
    """Baca file JSON di path, kembalikan list of Barang yang sudah divalidasi.
    Kalau file belum ada -> []. Kalau isinya tidak valid, biarkan ValidationError muncul.
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
