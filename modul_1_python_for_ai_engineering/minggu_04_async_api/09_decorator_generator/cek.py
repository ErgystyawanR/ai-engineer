"""Tes otomatis untuk level 09 (decorator & generator). Jangan diubah."""

import types


def _hitung_mundur(m):
    g = m.hitung_mundur(3)
    assert isinstance(g, types.GeneratorType), "harus generator (pakai yield)"
    assert list(g) == [3, 2, 1]
    assert list(m.hitung_mundur(1)) == [1]
    assert list(m.hitung_mundur(0)) == []


def _potong_batch(m):
    assert isinstance(m.potong_batch([1, 2], 1), types.GeneratorType), "harus generator (pakai yield)"
    assert list(m.potong_batch([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    assert list(m.potong_batch([1, 2, 3, 4], 2)) == [[1, 2], [3, 4]]
    assert list(m.potong_batch([], 2)) == []
    assert list(m.potong_batch(["a"], 5)) == [["a"]]


def _jumlah_kuadrat(m):
    assert m.jumlah_kuadrat(0) == 0
    assert m.jumlah_kuadrat(3) == 14
    assert m.jumlah_kuadrat(5) == 55


def _hitung_panggilan(m):
    @m.hitung_panggilan
    def halo():
        return "halo"

    assert halo.panggilan == 0
    assert halo() == "halo"
    assert halo.panggilan == 1
    assert halo() == "halo"
    assert halo.panggilan == 2
    assert halo.__name__ == "halo"


def _ulang(m):
    @m.ulang(3)
    def sapa(nama):
        return "hi " + nama

    assert sapa("Ani") == ["hi Ani", "hi Ani", "hi Ani"]
    assert sapa.__name__ == "sapa"

    @m.ulang(1)
    def satu():
        return 1

    assert satu() == [1]
    assert satu.__name__ == "satu"


DAFTAR = [
    ("1. hitung_mundur (generator)", _hitung_mundur),
    ("2. potong_batch (generator)", _potong_batch),
    ("3. jumlah_kuadrat (generator expression)", _jumlah_kuadrat),
    ("4. decorator hitung_panggilan", _hitung_panggilan),
    ("5. decorator ulang(kali)", _ulang),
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
