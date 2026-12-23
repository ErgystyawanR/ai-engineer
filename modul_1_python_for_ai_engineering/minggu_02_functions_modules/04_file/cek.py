"""Tes otomatis untuk level 04. Jangan diubah."""

import tempfile
from pathlib import Path


def _tulis_teks(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "a.txt"
        m.tulis_teks(p, "halo dunia")
        assert p.read_text(encoding="utf-8") == "halo dunia"
        m.tulis_teks(p, "isi baru")
        assert p.read_text(encoding="utf-8") == "isi baru"
        p2 = Path(d) / "b.txt"
        m.tulis_teks(str(p2), "pakai str")
        assert p2.read_text(encoding="utf-8") == "pakai str"


def _baca_teks(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "a.txt"
        p.write_text("isi awal\nbaris 2", encoding="utf-8")
        assert m.baca_teks(p) == "isi awal\nbaris 2"
        p2 = Path(d) / "b.txt"
        p2.write_bytes("caf\u00e9".encode("utf-8"))
        assert m.baca_teks(str(p2)) == "caf\u00e9"


def _tambah_baris(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "a.txt"
        m.tambah_baris(p, "satu")
        m.tambah_baris(p, "dua")
        assert p.read_text(encoding="utf-8") == "satu\ndua\n"


def _hitung_baris(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "a.txt"
        p.write_text("a\nb\nc\n", encoding="utf-8")
        assert m.hitung_baris(p) == 3
        p.write_text("", encoding="utf-8")
        assert m.hitung_baris(p) == 0
        p.write_text("satu baris", encoding="utf-8")
        assert m.hitung_baris(p) == 1


def _tulis_csv(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "data.csv"
        data = [{"nama": "Ani", "nilai": 90}, {"nama": "Budi", "nilai": 85}]
        m.tulis_csv(p, data)
        baris = p.read_text(encoding="utf-8").splitlines()
        assert baris[0].strip() == "nama,nilai"
        assert baris[1].strip() == "Ani,90"
        assert baris[2].strip() == "Budi,85"
        p2 = Path(d) / "kosong.csv"
        m.tulis_csv(p2, [])
        assert p2.read_text(encoding="utf-8").splitlines()[0].strip() == "nama,nilai"


def _baca_csv(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "data.csv"
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write("nama,nilai\nAni,90\nBudi,85\n")
        assert m.baca_csv(p) == [
            {"nama": "Ani", "nilai": "90"},
            {"nama": "Budi", "nilai": "85"},
        ]
        p2 = Path(d) / "luar.csv"
        with open(p2, "w", encoding="utf-8", newline="") as f:
            f.write("nama,nilai\r\nCitra,77\r\n")
        assert m.baca_csv(p2) == [{"nama": "Citra", "nilai": "77"}]


def _json(m):
    import json

    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "data.json"
        data = {"nama": "Ani", "hobi": ["baca", "kode"], "aktif": True}
        m.simpan_json(p, data)
        assert json.loads(p.read_text(encoding="utf-8")) == data
        assert m.muat_json(p) == data
        m.simpan_json(p, ["caf\u00e9", 1, None])
        assert m.muat_json(p) == ["caf\u00e9", 1, None]
        assert m.muat_json(Path(d) / "tidak_ada.json") is None


def _cari_baris(m):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "a.txt"
        p.write_text("Saya belajar Python\nBelajar coding\npython itu seru\n", encoding="utf-8")
        assert m.cari_baris(p, "PYTHON") == ["Saya belajar Python", "python itu seru"]
        assert m.cari_baris(p, "tidak ada") == []


DAFTAR = [
    ("1. tulis_teks", _tulis_teks),
    ("2. baca_teks", _baca_teks),
    ("3. tambah_baris", _tambah_baris),
    ("4. hitung_baris", _hitung_baris),
    ("5. tulis_csv", _tulis_csv),
    ("6. baca_csv", _baca_csv),
    ("7. simpan_json + muat_json", _json),
    ("8. cari_baris", _cari_baris),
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
