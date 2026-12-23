"""Tes otomatis untuk level 08 (Pydantic). Jangan diubah."""

import json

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


def _siswa(m):
    assert issubclass(m.Siswa, BaseModel)
    assert m.Siswa.model_fields, "field model Siswa belum diisi"
    s = m.Siswa(nama="Ani", umur=15)
    assert s.nama == "Ani"
    assert s.umur == 15
    assert s.kelas == "X"
    assert m.Siswa(nama="Ani", umur=15, kelas="XI").kelas == "XI"
    _harus_validation_error(m.Siswa, nama="", umur=15)
    _harus_validation_error(m.Siswa, nama="x" * 51, umur=15)
    _harus_validation_error(m.Siswa, nama="Ani", umur=4)
    _harus_validation_error(m.Siswa, nama="Ani", umur=101)
    _harus_validation_error(m.Siswa, nama="Ani")


def _produk(m):
    assert issubclass(m.Produk, BaseModel)
    assert m.Produk.model_fields, "field model Produk belum diisi"
    p = m.Produk(nama="Pensil", harga=2500, stok=2)
    assert p.nama == "Pensil"
    assert p.harga == 2500.0
    assert p.stok == 2
    assert isinstance(p.harga, float)
    _harus_validation_error(m.Produk, nama="", harga=1000, stok=1)
    _harus_validation_error(m.Produk, nama="x" * 101, harga=1000, stok=1)
    _harus_validation_error(m.Produk, nama="A", harga=0, stok=1)
    _harus_validation_error(m.Produk, nama="A", harga=-5, stok=1)
    _harus_validation_error(m.Produk, nama="A", harga=1000, stok=-1)


def _pesanan(m):
    assert m.Pesanan.model_fields, "field model Pesanan belum diisi"
    p1 = m.Produk(nama="Pensil", harga=2500.0, stok=2)
    p2 = m.Produk(nama="Buku", harga=1000.0, stok=3)
    pesanan = m.Pesanan(pembeli="Ani", items=[p1, p2])
    assert pesanan.total() == 8000.0
    assert m.Pesanan(pembeli="Ani", items=[p1]).total() == 5000.0
    _harus_validation_error(m.Pesanan, pembeli="", items=[p1])
    _harus_validation_error(m.Pesanan, pembeli="Ani", items=[])
    _harus_validation_error(
        m.Pesanan, pembeli="Ani", items=[{"nama": "X", "harga": -1, "stok": 1}]
    )
    utuh = m.Pesanan(pembeli="Ani", items=[{"nama": "X", "harga": 100, "stok": 1}])
    assert utuh.total() == 100.0


def _validasi_produk(m):
    p = m.validasi_produk({"nama": "Pensil", "harga": 2500, "stok": 2})
    assert isinstance(p, m.Produk)
    assert p.harga == 2500.0
    _harus_validation_error(m.validasi_produk, {"nama": "Pensil", "harga": 0, "stok": 2})


def _produk_ke_json(m):
    p = m.Produk(nama="Pensil", harga=2500.0, stok=2)
    teks = m.produk_ke_json(p)
    assert isinstance(teks, str)
    assert json.loads(teks) == {"nama": "Pensil", "harga": 2500.0, "stok": 2}
    assert m.Produk.model_validate_json(teks) == p


DAFTAR = [
    ("1. model Siswa", _siswa),
    ("2. model Produk", _produk),
    ("3. model Pesanan (nested + total)", _pesanan),
    ("4. validasi_produk", _validasi_produk),
    ("5. produk_ke_json", _produk_ke_json),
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
