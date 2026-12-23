"""Tes otomatis untuk level 01. Jangan diubah."""


def _sapa(m):
    assert m.sapa("Budi") == "Halo, Budi!"
    assert m.sapa("Ani") == "Halo, Ani!"


def _luas(m):
    assert m.luas_persegi_panjang(3, 4) == 12
    assert m.luas_persegi_panjang(0, 99) == 0


def _ganjil_genap(m):
    assert m.ganjil_atau_genap(4) == "genap"
    assert m.ganjil_atau_genap(7) == "ganjil"
    assert m.ganjil_atau_genap(0) == "genap"
    assert m.ganjil_atau_genap(-3) == "ganjil"


def _jumlah(m):
    assert m.jumlah_sampai(4) == 10
    assert m.jumlah_sampai(1) == 1
    assert m.jumlah_sampai(0) == 0
    assert m.jumlah_sampai(-5) == 0


def _faktorial(m):
    assert m.faktorial(0) == 1
    assert m.faktorial(1) == 1
    assert m.faktorial(5) == 120


def _balik(m):
    assert m.balik_teks("python") == "nohtyp"
    assert m.balik_teks("") == ""
    assert m.balik_teks("a") == "a"


def _vokal(m):
    assert m.hitung_vokal("Belajar Python") == 4
    assert m.hitung_vokal("AEIOU aeiou") == 10
    assert m.hitung_vokal("xyz") == 0


def _nilai(m):
    assert m.nilai_huruf(100) == "A"
    assert m.nilai_huruf(85) == "A"
    assert m.nilai_huruf(84) == "B"
    assert m.nilai_huruf(75) == "B"
    assert m.nilai_huruf(65) == "C"
    assert m.nilai_huruf(55) == "D"
    assert m.nilai_huruf(54) == "E"
    assert m.nilai_huruf(-1) == "tidak valid"
    assert m.nilai_huruf(101) == "tidak valid"


def _fizzbuzz(m):
    assert m.fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert m.fizzbuzz(15)[-1] == "FizzBuzz"
    assert m.fizzbuzz(15)[2] == "Fizz"
    assert m.fizzbuzz(0) == []


def _tabel(m):
    hasil = m.tabel_kali(2)
    assert len(hasil) == 10
    assert hasil[0] == "2 x 1 = 2"
    assert hasil[9] == "2 x 10 = 20"


DAFTAR = [
    ("1. sapa", _sapa),
    ("2. luas_persegi_panjang", _luas),
    ("3. ganjil_atau_genap", _ganjil_genap),
    ("4. jumlah_sampai", _jumlah),
    ("5. faktorial", _faktorial),
    ("6. balik_teks", _balik),
    ("7. hitung_vokal", _vokal),
    ("8. nilai_huruf", _nilai),
    ("9. fizzbuzz", _fizzbuzz),
    ("10. tabel_kali", _tabel),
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
