"""Tes otomatis untuk level 07 (exception & type hints). Jangan diubah."""

from typing import get_args, get_origin, get_type_hints


def _harus_error(tipe, fungsi, *args):
    try:
        fungsi(*args)
    except NotImplementedError:
        raise
    except tipe:
        return
    except Exception as e:
        raise AssertionError(
            f"harusnya raise {tipe.__name__}, tapi dapat {type(e).__name__}"
        )
    raise AssertionError(f"harusnya raise {tipe.__name__}, tapi tidak ada error")


def _validasi_umur(m):
    assert m.validasi_umur(20) == 20
    assert m.validasi_umur(0) == 0
    assert m.validasi_umur(150) == 150
    _harus_error(ValueError, m.validasi_umur, -1)
    _harus_error(ValueError, m.validasi_umur, 151)


def _ulang_teks(m):
    assert m.ulang_teks("ha", 3) == "hahaha"
    assert m.ulang_teks("ha", 0) == ""
    _harus_error(TypeError, m.ulang_teks, 123, 2)
    _harus_error(TypeError, m.ulang_teks, "ha", "2")
    _harus_error(ValueError, m.ulang_teks, "ha", -1)


def _tarik(m):
    assert issubclass(m.SaldoKurang, Exception)
    assert m.tarik(5000, 2000) == 3000
    assert m.tarik(1000, 1000) == 0
    _harus_error(m.SaldoKurang, m.tarik, 1000, 5000)
    _harus_error(ValueError, m.tarik, 1000, -1)


def _tipe_cocok(hint, harapan):
    if (get_origin(hint) or hint) != (get_origin(harapan) or harapan):
        return False
    return get_args(hint) == get_args(harapan)


def _hitung_total(m):
    assert m.hitung_total([10000, 20000], 10) == 27000.0
    assert m.hitung_total([5000]) == 5000.0
    assert m.hitung_total([]) == 0.0
    hints = get_type_hints(m.hitung_total)
    assert set(hints) == {"harga", "diskon", "return"}, f"type hint belum lengkap: {hints}"
    assert _tipe_cocok(hints["harga"], list[int]), f"hint harga salah: {hints['harga']}"
    assert hints["diskon"] is float, f"hint diskon salah: {hints['diskon']}"
    assert hints["return"] is float, f"hint return salah: {hints['return']}"


def _cari_nama(m):
    assert m.cari_nama(["Ani", "Budi", "Andi"], "AN") == ["Ani", "Andi"]
    assert m.cari_nama(["Ani"], "x") == []
    assert m.cari_nama([], "x") == []
    hints = get_type_hints(m.cari_nama)
    assert set(hints) == {"nama", "kata", "return"}, f"type hint belum lengkap: {hints}"
    assert _tipe_cocok(hints["nama"], list[str]), f"hint nama salah: {hints['nama']}"
    assert hints["kata"] is str, f"hint kata salah: {hints['kata']}"
    assert _tipe_cocok(hints["return"], list[str]), f"hint return salah: {hints['return']}"


DAFTAR = [
    ("1. validasi_umur (raise ValueError)", _validasi_umur),
    ("2. ulang_teks (TypeError / ValueError)", _ulang_teks),
    ("3. tarik (exception buatan sendiri)", _tarik),
    ("4. hitung_total (type hint + diskon)", _hitung_total),
    ("5. cari_nama (type hint + filter)", _cari_nama),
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
