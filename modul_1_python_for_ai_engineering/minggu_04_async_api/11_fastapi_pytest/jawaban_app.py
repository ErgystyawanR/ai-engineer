r"""Kunci jawaban Latihan FastAPI + Pytest: API Tugas (data disimpan di memori)

Lihat caranya di docstring app.py atau README utama.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="API Tugas")

DATA = []
BERIKUTNYA = 1


class TugasMasuk(BaseModel):
    judul: str = Field(min_length=1, max_length=100)


@app.get("/")
def akar():
    return {"pesan": "API Tugas siap"}


@app.get("/tugas")
def daftar_tugas():
    return DATA


@app.get("/tugas/{id_tugas}")
def ambil_tugas(id_tugas: int):
    for tugas in DATA:
        if tugas["id"] == id_tugas:
            return tugas
    raise HTTPException(status_code=404, detail="Tugas tidak ditemukan")


@app.post("/tugas", status_code=201)
def buat_tugas(masuk: TugasMasuk):
    global BERIKUTNYA
    tugas = {"id": BERIKUTNYA, "judul": masuk.judul, "selesai": False}
    DATA.append(tugas)
    BERIKUTNYA += 1
    return tugas


@app.put("/tugas/{id_tugas}/selesai")
def selesaikan_tugas(id_tugas: int):
    for tugas in DATA:
        if tugas["id"] == id_tugas:
            tugas["selesai"] = True
            return tugas
    raise HTTPException(status_code=404, detail="Tugas tidak ditemukan")


@app.delete("/tugas/{id_tugas}", status_code=204)
def hapus_tugas(id_tugas: int):
    for i, tugas in enumerate(DATA):
        if tugas["id"] == id_tugas:
            del DATA[i]
            return None
    raise HTTPException(status_code=404, detail="Tugas tidak ditemukan")
