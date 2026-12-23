"""Tes otomatis untuk level 06 (OOP). Jangan diubah."""


def _buku(m):
    b = m.Buku("Laskar Pelangi", "Andrea Hirata", 529)
    assert b.judul == "Laskar Pelangi"
    assert b.penulis == "Andrea Hirata"
    assert b.halaman == 529
    assert b.ringkas() == "Laskar Pelangi - Andrea Hirata (529 halaman)"
    tipis = m.Buku("Buku Tipis", "Ani")
    assert tipis.halaman == 100
    tipis.judul = "Diganti"
    assert tipis.judul == "Diganti"


def _rekening(m):
    r = m.RekeningBank()
    assert r.saldo == 0
    assert r.setor(50000) == 50000
    assert r.tarik(20000) is True
    assert r.saldo == 30000
    assert r.tarik(99999) is False
    assert r.saldo == 30000
    assert m.RekeningBank(1000).saldo == 1000


def _hewan(m):
    k = m.Kucing("Miko")
    assert isinstance(k, m.Hewan)
    assert k.nama == "Miko"
    assert k.suara() == "Meong"
    assert k.perkenalan() == "Miko bersuara Meong"
    h = m.Hewan("Umum")
    assert isinstance(h.suara(), str)
    assert h.perkenalan() == f"Umum bersuara {h.suara()}"


def _keranjang(m):
    k = m.Keranjang()
    assert len(k) == 0
    assert k.total() == 0
    k.tambah("Apel", 2000)
    k.tambah("Roti", 3000)
    assert len(k) == 2
    assert k.total() == 5000


def _suhu(m):
    s = m.Suhu(100)
    assert s.celsius == 100
    assert s.fahrenheit == 212.0
    assert abs(m.Suhu(0).fahrenheit - 32.0) < 1e-9
    assert abs(m.Suhu.dari_fahrenheit(32).celsius - 0.0) < 1e-9
    assert abs(m.Suhu.dari_fahrenheit(212).celsius - 100.0) < 1e-9
    assert isinstance(m.Suhu.dari_fahrenheit(32), m.Suhu)
    try:
        s.fahrenheit = 50
    except AttributeError:
        pass
    else:
        raise AssertionError("s.fahrenheit = 50 harusnya AttributeError")


DAFTAR = [
    ("1. class Buku", _buku),
    ("2. class RekeningBank", _rekening),
    ("3. class Hewan + Kucing (inheritance)", _hewan),
    ("4. class Keranjang (__len__)", _keranjang),
    ("5. class Suhu (@property, @classmethod)", _suhu),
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
