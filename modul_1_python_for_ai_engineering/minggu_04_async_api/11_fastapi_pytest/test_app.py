"""Tes pytest untuk API Tugas. Jangan diubah.

Secara default mengetes app.py. Set env APP_MODUL=jawaban_app untuk mengetes kunci.
"""

import importlib.util
import os
from pathlib import Path

from fastapi.testclient import TestClient

_path = Path(__file__).resolve().parent / (os.environ.get("APP_MODUL", "app") + ".py")
_spec = importlib.util.spec_from_file_location("app_tugas", _path)
modul = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(modul)
client = TestClient(modul.app)


def test_akar():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json() == {"pesan": "API Tugas siap"}


def test_daftar_tugas_berupa_list():
    r = client.get("/tugas")
    assert r.status_code == 200
    assert isinstance(r.json(), list)


def test_buat_dan_ambil_tugas():
    r = client.post("/tugas", json={"judul": "Belajar FastAPI"})
    assert r.status_code == 201, r.text
    tugas = r.json()
    assert tugas["judul"] == "Belajar FastAPI"
    assert tugas["selesai"] is False
    assert isinstance(tugas["id"], int)
    r2 = client.get(f"/tugas/{tugas['id']}")
    assert r2.status_code == 200
    assert r2.json() == tugas


def test_judul_tidak_valid_ditolak_422():
    assert client.post("/tugas", json={"judul": ""}).status_code == 422
    assert client.post("/tugas", json={"judul": "x" * 101}).status_code == 422
    assert client.post("/tugas", json={}).status_code == 422


def test_id_tidak_ada_404():
    assert client.get("/tugas/999999").status_code == 404


def test_selesai():
    tugas = client.post("/tugas", json={"judul": "Olahraga"}).json()
    r = client.put(f"/tugas/{tugas['id']}/selesai")
    assert r.status_code == 200
    assert r.json()["selesai"] is True
    assert r.json()["id"] == tugas["id"]
    assert client.put("/tugas/999999/selesai").status_code == 404


def test_hapus():
    tugas = client.post("/tugas", json={"judul": "Sementara"}).json()
    assert client.delete(f"/tugas/{tugas['id']}").status_code == 204
    assert client.get(f"/tugas/{tugas['id']}").status_code == 404
    assert client.delete(f"/tugas/{tugas['id']}").status_code == 404
