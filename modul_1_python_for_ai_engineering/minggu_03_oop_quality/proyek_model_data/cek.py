"""Tes otomatis untuk proyek minggu 3 (Model Data Tervalidasi). Jangan diubah."""

import json
import tempfile
from pathlib import Path

from pydantic import BaseModel, ValidationError


def _harus_validation_error(fungsi, *args, **kwargs):
    try:
        fungsi(*args, **kwargs)
    except NotImplementedError:
        raise
    except ValidationError:
        return
    except Exception as e:
        raise AssertionError(
            f"harusnya ValidationError, tapi dapat {type(e).__name__}: {e}"
        )
    raise AssertionError("harusnya ValidationError, tapi tidak ada error")


def _data_valid():
    return {"kode": "AB-123", "nama": "Pensil", "harga": 2500, "jumlah": 4}


def _barang(m, **ubah):
    return m.Barang(**{**_data_valid(), **ubah})


def _model(m):
    assert issubclass(m.Barang, BaseModel)
    assert m.Barang.model_fields, "field model Barang belum diisi"
    b = m.Barang(**_data_valid())
    assert b.kode == "AB-123"
    assert b.nama == "Pensil"
    assert b.harga == 2500.0
    assert b.jumlah == 4
    assert b.diskon == 0.0
    assert _barang(m, diskon=25).diskon == 25.0
    _harus_validation_error(m.Barang, **{**_data_valid(), "kode": "ab-123"})
    _harus_validation_error(m.Barang, **{**_data_valid(), "kode": "AB-12"})
    _harus_validation_error(m.Barang, **{**_data_valid(), "kode": "ABC-123"})
    _harus_validation_error(m.Barang, **{**_data_valid(), "nama": ""})
    _harus_validation_error(m.Barang, **{**_data_valid(), "nama": "x" * 61})
    _harus_validation_error(m.Barang, **{**_data_valid(), "harga": 0})
    _harus_validation_error(m.Barang, **{**_data_valid(), "harga": -1})
    _harus_validation_error(m.Barang, **{**_data_valid(), "jumlah": -1})
    _harus_validation_error(m.Barang, **{**_data_valid(), "diskon": -1})
    _harus_validation_error(m.Barang, **{**_data_valid(), "diskon": 101})


def _harga_akhir(m):
    assert _barang(m, diskon=10).harga_akhir() == 2250.0
    assert _barang(m).harga_akhir() == 2500.0
    assert _barang(m, harga=1000, diskon=33).harga_akhir() == 670.0


def _validasi_baris(m):
    data = [
        _data_valid(),
        {"kode": "salah", "nama": "Rusak", "harga": 2500, "jumlah": 1},
        {"kode": "CD-456", "nama": "Buku", "harga": 1000, "jumlah": 2},
        {"kode": "EF-789", "nama": "Gratis", "harga": 0, "jumlah": 1},
    ]
    valid, error = m.validasi_baris(data)
    assert [b.nama for b in valid] == ["Pensil", "Buku"]
    assert all(isinstance(b, m.Barang) for b in valid)
    assert [e["baris"] for e in error] == [2, 4]
    assert all(isinstance(e["alasan"], str) and e["alasan"] for e in error)
    assert m.validasi_baris([]) == ([], [])


def _ringkasan(m):
    barang = [
        _barang(m, kode="AB-123", nama="Pensil", harga=2500, jumlah=4, diskon=10),
        _barang(m, kode="CD-456", nama="Buku", harga=1000, jumlah=3),
    ]
    assert m.ringkasan(barang) == {
        "jumlah_jenis": 2,
        "total_stok": 7,
        "nilai_katalog": 12000.0,
    }
    assert m.ringkasan([]) == {"jumlah_jenis": 0, "total_stok": 0, "nilai_katalog": 0.0}


def _simpan_muat(m):
    barang = [_barang(m, diskon=10), _barang(m, kode="CD-456", nama="Buku", harga=1000, jumlah=3)]
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "katalog.json"
        assert m.muat_katalog(p) == []
        m.simpan_katalog(p, barang)
        isi = json.loads(p.read_text(encoding="utf-8"))
        assert isi == [
            {"kode": "AB-123", "nama": "Pensil", "harga": 2500.0, "jumlah": 4, "diskon": 10.0},
            {"kode": "CD-456", "nama": "Buku", "harga": 1000.0, "jumlah": 3, "diskon": 0.0},
        ]
        assert m.muat_katalog(p) == barang
        rusak = Path(d) / "rusak.json"
        rusak.write_text(json.dumps([{**_data_valid(), "kode": "XX"}]), encoding="utf-8")
        _harus_validation_error(m.muat_katalog, rusak)


DAFTAR = [
    ("1. model Barang", _model),
    ("2. harga_akhir", _harga_akhir),
    ("3. validasi_baris", _validasi_baris),
    ("4. ringkasan", _ringkasan),
    ("5. simpan_katalog + muat_katalog", _simpan_muat),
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
