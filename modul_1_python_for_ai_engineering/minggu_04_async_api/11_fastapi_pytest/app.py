r"""Latihan FastAPI + Pytest: API Tugas (data disimpan di memori)

Dokumentasi endpoint (semua balasan dalam JSON):
    GET    /                      -> {"pesan": "API Tugas siap"}
    GET    /tugas                 -> list semua tugas
    GET    /tugas/{id_tugas}      -> satu tugas, 404 kalau tidak ada
    POST   /tugas                 -> buat tugas baru (status 201), body {"judul": "..."}
                                     judul wajib, panjang 1..100 (kalau salah -> 422 otomatis dari Pydantic)
    PUT    /tugas/{id_tugas}/selesai -> tandai selesai=True, 404 kalau tidak ada
    DELETE /tugas/{id_tugas}      -> hapus tugas (status 204), 404 kalau tidak ada

Bentuk satu tugas: {"id": 1, "judul": "Belajar FastAPI", "selesai": False}
id naik 1 mulai dari 1.

Cara tes (dari folder D:\BelajarPython):
    .\.venv\Scripts\python.exe -m pytest modul_1_python_for_ai_engineering\minggu_04_async_api\11_fastapi_pytest -q

Lihat kunci jawaban:
    $env:APP_MODUL="jawaban_app"; .\.venv\Scripts\python.exe -m pytest modul_1_python_for_ai_engineering\minggu_04_async_api\11_fastapi_pytest -q; Remove-Item Env:APP_MODUL

Coba manual (dari folder ini):
    ..\..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload
    lalu buka http://127.0.0.1:8000/docs

Isi semua TODO. Jangan ubah nama variabel `app` dan bentuk data.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="API Tugas")

DATA = []  # list tugas
BERIKUTNYA = 1  # id untuk tugas berikutnya


class TugasMasuk(BaseModel):
    judul: str = Field(min_length=1, max_length=100)


@app.get("/")
def akar():
    return {"pesan": "API Tugas siap"}


@app.get("/tugas")
def daftar_tugas():
    # TODO: kembalikan list DATA
    raise NotImplementedError


@app.get("/tugas/{id_tugas}")
def ambil_tugas(id_tugas: int):
    # TODO: cari tugas dengan id id_tugas; kalau tidak ada raise HTTPException(404, "Tugas tidak ditemukan")
    raise NotImplementedError


@app.post("/tugas", status_code=201)
def buat_tugas(masuk: TugasMasuk):
    # TODO: buat tugas baru {"id": BERIKUTNYA, "judul": masuk.judul, "selesai": False},
    # tambahkan ke DATA, naikkan BERIKUTNYA, kembalikan tugasnya
    raise NotImplementedError


@app.put("/tugas/{id_tugas}/selesai")
def selesaikan_tugas(id_tugas: int):
    # TODO: ubah selesai jadi True; 404 kalau tidak ada; kembalikan tugas yang sudah diubah
    raise NotImplementedError


@app.delete("/tugas/{id_tugas}", status_code=204)
def hapus_tugas(id_tugas: int):
    # TODO: hapus dari DATA; 404 kalau tidak ada; tidak perlu return apa-apa
    raise NotImplementedError
