"""Tes pytest untuk proyek REST API Katalog Buku. Jangan diubah.

Secara default mengetes app.py. Set env APP_MODUL=jawaban_app untuk mengetes kunci.
Data tes ditulis ke folder sementara, jadi file data/buku.json milikmu tidak tersentuh.
"""

import importlib.util
import json
import os
import tempfile
from pathlib import Path

os.environ["DATA_BUKU"] = str(Path(tempfile.mkdtemp()) / "buku.json")

from fastapi.testclient import TestClient

_path = Path(__file__).resolve().parent / (os.environ.get("APP_MODUL", "app") + ".py")
_spec = importlib.util.spec_from_file_location("app_katalog", _path)
modul = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(modul)
client = TestClient(modul.app)
BERKAS = Path(os.environ["DATA_BUKU"])

BUKU_VALID = {
    "judul": "Belajar Python",
    "penulis": "Ani",
    "tahun": 2024,
    "harga": 99000.0,
}


def _tambah(**ubah):
    r = client.post("/buku", json={**BUKU_VALID, **ubah})
    assert r.status_code == 201, r.text
    return r.json()


def test_daftar_buku_berupa_list():
    r = client.get("/buku")
    assert r.status_code == 200
    assert isinstance(r.json(), list)


def test_tambah_dan_ambil_buku():
    buku = _tambah(judul="Buku Unik A")
    assert isinstance(buku["id"], int)
    assert buku["judul"] == "Buku Unik A"
    assert buku["penulis"] == "Ani"
    assert buku["tahun"] == 2024
    assert buku["harga"] == 99000.0
    r = client.get(f"/buku/{buku['id']}")
    assert r.status_code == 200
    assert r.json() == buku
    assert client.get("/buku/999999").status_code == 404


def test_id_terus_naik():
    a = _tambah(judul="Naik 1")
    b = _tambah(judul="Naik 2")
    assert b["id"] == a["id"] + 1


def test_validasi_data_ditolak_422():
    assert client.post("/buku", json={**BUKU_VALID, "judul": ""}).status_code == 422
    assert client.post("/buku", json={**BUKU_VALID, "tahun": 3000}).status_code == 422
    assert client.post("/buku", json={**BUKU_VALID, "harga": -1}).status_code == 422
    assert client.post("/buku", json={**BUKU_VALID, "harga": 0}).status_code == 422
    assert client.post("/buku", json={"judul": "Tanpa penulis"}).status_code == 422


def test_filter_penulis():
    _tambah(judul="F1", penulis="PenulisUnikX")
    _tambah(judul="F2", penulis="PenulisUnikX")
    _tambah(judul="F3", penulis="OrangLain")
    hasil = client.get("/buku", params={"penulis": "penulisunikx"})
    assert hasil.status_code == 200
    assert sorted(b["judul"] for b in hasil.json()) == ["F1", "F2"]


def test_ubah_buku():
    buku = _tambah(judul="Judul Lama")
    baru = {"judul": "Judul Baru", "penulis": "Budi", "tahun": 2020, "harga": 50000.0}
    r = client.put(f"/buku/{buku['id']}", json=baru)
    assert r.status_code == 200
    assert r.json() == {"id": buku["id"], **baru}
    assert client.get(f"/buku/{buku['id']}").json() == {"id": buku["id"], **baru}
    assert client.put("/buku/999999", json=baru).status_code == 404
    assert client.put(f"/buku/{buku['id']}", json={**baru, "harga": 0}).status_code == 422


def test_hapus_buku():
    buku = _tambah(judul="Akan dihapus")
    assert client.delete(f"/buku/{buku['id']}").status_code == 204
    assert client.get(f"/buku/{buku['id']}").status_code == 404
    assert client.delete(f"/buku/{buku['id']}").status_code == 404


def test_tersimpan_ke_file():
    buku = _tambah(judul="Tersimpan di file")
    assert BERKAS.exists()
    isi = json.loads(BERKAS.read_text(encoding="utf-8"))
    assert any(x["id"] == buku["id"] and x["judul"] == "Tersimpan di file" for x in isi)
