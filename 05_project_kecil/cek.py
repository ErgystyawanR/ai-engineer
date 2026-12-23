"""Tes otomatis untuk level 05. Jangan diubah."""

import json
import tempfile
from pathlib import Path


def _muat_kosong(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "tugas.json"
        assert m.muat_tugas(p) == []


def _simpan(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "tugas.json"
        data = [{"id": 1, "judul": "A", "selesai": False}]
        m.simpan_tugas(p, data)
        assert json.loads(p.read_text(encoding="utf-8")) == data


def _tambah(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "tugas.json"
        t = m.tambah_tugas(p, "Belajar Python")
        assert t == {"id": 1, "judul": "Belajar Python", "selesai": False}
        t2 = m.tambah_tugas(p, "Olahraga")
        assert t2["id"] == 2
        assert [x["judul"] for x in m.muat_tugas(p)] == ["Belajar Python", "Olahraga"]


def _tandai(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "tugas.json"
        m.tambah_tugas(p, "Satu")
        m.tambah_tugas(p, "Dua")
        assert m.tandai_selesai(p, 2) is True
        tugas = m.muat_tugas(p)
        assert tugas[0]["selesai"] is False
        assert tugas[1]["selesai"] is True
        assert m.tandai_selesai(p, 99) is False
        assert len(m.muat_tugas(p)) == 2


def _hapus(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "tugas.json"
        m.tambah_tugas(p, "Satu")
        m.tambah_tugas(p, "Dua")
        assert m.hapus_tugas(p, 1) is True
        assert [x["judul"] for x in m.muat_tugas(p)] == ["Dua"]
        assert m.hapus_tugas(p, 99) is False
        assert len(m.muat_tugas(p)) == 1


def _cari(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "tugas.json"
        m.tambah_tugas(p, "Belajar Python")
        m.tambah_tugas(p, "Olahraga")
        m.tambah_tugas(p, "Belajar Git")
        hasil = m.cari_tugas(p, "belajar")
        assert [x["judul"] for x in hasil] == ["Belajar Python", "Belajar Git"]
        assert m.cari_tugas(p, "xyz") == []


def _ringkasan(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "tugas.json"
        assert m.ringkasan(p) == "0 dari 0 tugas selesai"
        m.tambah_tugas(p, "Satu")
        m.tambah_tugas(p, "Dua")
        m.tambah_tugas(p, "Tiga")
        m.tandai_selesai(p, 1)
        assert m.ringkasan(p) == "1 dari 3 tugas selesai"


DAFTAR = [
    ("1. muat_tugas", _muat_kosong),
    ("2. simpan_tugas", _simpan),
    ("3. tambah_tugas", _tambah),
    ("4. tandai_selesai", _tandai),
    ("5. hapus_tugas", _hapus),
    ("6. cari_tugas", _cari),
    ("7. ringkasan", _ringkasan),
]


def jalankan(modul):
    lulus = 0
    for nama, fungsi in DAFTAR:
        try:
            fungsi(modul)
        except NotImplementedError:
            print(f"[ ] {nama} - belum dikerjakan")
        except AssertionError as e:
            print(f"[X] {nama} - belum tepat" + (f" ({e})" if str(e) else ""))
        except Exception as e:
            print(f"[X] {nama} - error {type(e).__name__}: {e}")
        else:
            print(f"[V] {nama} - LULUS")
            lulus += 1
    total = len(DAFTAR)
    print(f"\nSkor: {lulus}/{total} lulus")
    if lulus < total:
        raise SystemExit(1)
