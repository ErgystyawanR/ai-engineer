r"""Proyek Minggu 4 - REST API mini project: Katalog Buku

Deliverable minggu 4 di roadmap: "REST API mini project".
API ini menggabungkan semuanya: Pydantic (validasi), file JSON (penyimpanan),
FastAPI (endpoint), dan pytest (tes).

Endpoint:
    GET    /buku                  -> list semua buku
                                     opsional ?penulis=nama (sama persis, tanpa peduli huruf besar/kecil)
    GET    /buku/{id_buku}        -> satu buku, 404 kalau tidak ada
    POST   /buku                  -> tambah buku (status 201), id otomatis naik mulai 1
    PUT    /buku/{id_buku}        -> ganti data buku (status 200), id tetap; 404 kalau tidak ada
    DELETE /buku/{id_buku}        -> hapus buku (status 204); 404 kalau tidak ada

Bentuk satu buku: {"id": 1, "judul": "...", "penulis": "...", "tahun": 2024, "harga": 99000.0}
Data disimpan di file JSON: env DATA_BUKU kalau diisi, kalau tidak -> data/buku.json di folder ini.

Cara tes (dari folder D:\BelajarPython):
    .\.venv\Scripts\python.exe -m pytest modul_1_python_for_ai_engineering\minggu_04_async_api\proyek_rest_api -q

Lihat kunci jawaban:
    $env:APP_MODUL="jawaban_app"; .\.venv\Scripts\python.exe -m pytest modul_1_python_for_ai_engineering\minggu_04_async_api\proyek_rest_api -q; Remove-Item Env:APP_MODUL

Coba manual (dari folder ini):
    ..\..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload
    lalu buka http://127.0.0.1:8000/docs

Isi semua TODO. Jangan ubah nama `app`, `BERKAS`, dan `BukuMasuk`.
"""

import json
import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

BERKAS = Path(
    os.environ.get("DATA_BUKU", Path(__file__).resolve().parent / "data" / "buku.json")
)

app = FastAPI(title="Katalog Buku")


class BukuMasuk(BaseModel):
    judul: str = Field(min_length=1, max_length=200)
    penulis: str = Field(min_length=1, max_length=100)
    tahun: int = Field(ge=1500, le=2100)
    harga: float = Field(gt=0)


def muat():
    """Baca daftar buku dari BERKAS. Kalau file belum ada, kembalikan []."""
    # TODO
    raise NotImplementedError


def simpan(daftar):
    """Tulis daftar buku ke BERKAS (buat foldernya dulu kalau belum ada)."""
    # TODO
    raise NotImplementedError


@app.get("/buku")
def daftar_buku(penulis: str | None = None):
    # TODO: muat semua buku; kalau penulis diisi, saring penulis yang sama (tanpa peduli huruf besar/kecil)
    raise NotImplementedError


@app.get("/buku/{id_buku}")
def ambil_buku(id_buku: int):
    # TODO: kembalikan buku dengan id id_buku; kalau tidak ada raise HTTPException(404, "Buku tidak ditemukan")
    raise NotImplementedError


@app.post("/buku", status_code=201)
def tambah_buku(masuk: BukuMasuk):
    # TODO: id baru = id terbesar + 1 (mulai 1); gabungkan {"id": ..., **masuk.model_dump()};
    # simpan; kembalikan bukunya
    raise NotImplementedError


@app.put("/buku/{id_buku}")
def ubah_buku(id_buku: int, masuk: BukuMasuk):
    # TODO: ganti data buku dengan id id_buku jadi {"id": id_buku, **masuk.model_dump()};
    # simpan; kembalikan yang baru; 404 kalau tidak ada
    raise NotImplementedError


@app.delete("/buku/{id_buku}", status_code=204)
def hapus_buku(id_buku: int):
    # TODO: hapus buku dengan id id_buku; simpan; 404 kalau tidak ada; tidak perlu return apa-apa
    raise NotImplementedError
