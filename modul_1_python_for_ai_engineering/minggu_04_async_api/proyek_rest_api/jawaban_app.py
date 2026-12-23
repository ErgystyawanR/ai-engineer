r"""Kunci jawaban proyek REST API Katalog Buku.

Lihat docstring app.py untuk aturan lengkap, atau README utama.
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
    try:
        return json.loads(BERKAS.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []


def simpan(daftar):
    BERKAS.parent.mkdir(parents=True, exist_ok=True)
    BERKAS.write_text(
        json.dumps(daftar, ensure_ascii=False, indent=2), encoding="utf-8"
    )


@app.get("/buku")
def daftar_buku(penulis: str | None = None):
    daftar = muat()
    if penulis is not None:
        daftar = [b for b in daftar if b["penulis"].lower() == penulis.lower()]
    return daftar


@app.get("/buku/{id_buku}")
def ambil_buku(id_buku: int):
    for buku in muat():
        if buku["id"] == id_buku:
            return buku
    raise HTTPException(status_code=404, detail="Buku tidak ditemukan")


@app.post("/buku", status_code=201)
def tambah_buku(masuk: BukuMasuk):
    daftar = muat()
    id_baru = max((b["id"] for b in daftar), default=0) + 1
    buku = {"id": id_baru, **masuk.model_dump()}
    daftar.append(buku)
    simpan(daftar)
    return buku


@app.put("/buku/{id_buku}")
def ubah_buku(id_buku: int, masuk: BukuMasuk):
    daftar = muat()
    for i, buku in enumerate(daftar):
        if buku["id"] == id_buku:
            baru = {"id": id_buku, **masuk.model_dump()}
            daftar[i] = baru
            simpan(daftar)
            return baru
    raise HTTPException(status_code=404, detail="Buku tidak ditemukan")


@app.delete("/buku/{id_buku}", status_code=204)
def hapus_buku(id_buku: int):
    daftar = muat()
    sisa = [b for b in daftar if b["id"] != id_buku]
    if len(sisa) == len(daftar):
        raise HTTPException(status_code=404, detail="Buku tidak ditemukan")
    simpan(sisa)
    return None
