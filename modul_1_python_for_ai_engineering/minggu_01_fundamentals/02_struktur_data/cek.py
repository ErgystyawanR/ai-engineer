"""Tes otomatis untuk level 02. Jangan diubah."""


def _rata_rata(m):
    assert m.rata_rata([1, 2, 3]) == 2.0
    assert m.rata_rata([5]) == 5.0
    assert m.rata_rata([]) is None


def _unik(m):
    assert m.unik([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert m.unik([]) == []
    assert m.unik(["a", "a"]) == ["a"]


def _urutkan_nama(m):
    asli = ["budi", "Ani", "citra"]
    assert m.urutkan_nama(asli) == ["Ani", "budi", "citra"]
    assert asli == ["budi", "Ani", "citra"]


def _nilai_tertinggi(m):
    assert m.nilai_tertinggi({"Ani": 80, "Budi": 90}) == "Budi"
    assert m.nilai_tertinggi({"Ani": 90, "Budi": 90}) == "Ani"
    assert m.nilai_tertinggi({}) is None


def _gabung_dict(m):
    a = {"x": 1, "y": 2}
    b = {"y": 9, "z": 3}
    assert m.gabung_dict(a, b) == {"x": 1, "y": 9, "z": 3}
    assert a == {"x": 1, "y": 2}
    assert b == {"y": 9, "z": 3}


def _kuadrat_genap(m):
    assert m.kuadrat_genap([1, 2, 3, 4]) == [4, 16]
    assert m.kuadrat_genap([]) == []
    assert m.kuadrat_genap([-2, 3]) == [4]


def _hitung_kata(m):
    assert m.hitung_kata("Halo halo dunia") == {"halo": 2, "dunia": 1}
    assert m.hitung_kata("") == {}
    assert m.hitung_kata("a b a") == {"a": 2, "b": 1}


def _transpose(m):
    assert m.transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert m.transpose([]) == []
    assert m.transpose([[1, 2], [3, 4]]) == [[1, 3], [2, 4]]


def _cari_duplikat(m):
    assert m.cari_duplikat([1, 2, 1, 3, 2]) == [1, 2]
    assert m.cari_duplikat([1, 2, 3]) == []
    assert m.cari_duplikat([4, 4, 4]) == [4]


def _kelompokkan(m):
    assert m.kelompokkan_lulus({"Ani": 80, "Budi": 60}, 75) == {
        "lulus": ["Ani"],
        "tidak lulus": ["Budi"],
    }
    assert m.kelompokkan_lulus({"Ani": 75, "Budi": 75}, 75) == {
        "lulus": ["Ani", "Budi"],
        "tidak lulus": [],
    }
    assert m.kelompokkan_lulus({}, 75) == {"lulus": [], "tidak lulus": []}


DAFTAR = [
    ("1. rata_rata", _rata_rata),
    ("2. unik", _unik),
    ("3. urutkan_nama", _urutkan_nama),
    ("4. nilai_tertinggi", _nilai_tertinggi),
    ("5. gabung_dict", _gabung_dict),
    ("6. kuadrat_genap", _kuadrat_genap),
    ("7. hitung_kata", _hitung_kata),
    ("8. transpose", _transpose),
    ("9. cari_duplikat", _cari_duplikat),
    ("10. kelompokkan_lulus", _kelompokkan),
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
