"""Tes otomatis untuk level 03. Jangan diubah."""


def _salam(m):
    assert m.salam() == "Halo, Dunia!"
    assert m.salam("Ani") == "Halo, Ani!"


def _jumlah_semua(m):
    assert m.jumlah_semua() == 0
    assert m.jumlah_semua(1, 2, 3) == 6
    assert m.jumlah_semua(5) == 5


def _buat_profil(m):
    assert m.buat_profil(nama="Budi", umur=20) == "nama=Budi, umur=20"
    assert m.buat_profil() == ""
    assert m.buat_profil(a=1, b=2) == "a=1, b=2"


def _terapkan(m):
    assert m.terapkan(lambda x: x * 2, [1, 2, 3]) == [2, 4, 6]
    assert m.terapkan(str, [1, 2]) == ["1", "2"]
    assert m.terapkan(lambda x: x, []) == []


def _penghitung(m):
    p = m.buat_penghitung()
    assert p() == 1
    assert p() == 2
    q = m.buat_penghitung()
    assert q() == 1
    assert p() == 3


def _bagi_aman(m):
    assert m.bagi_aman(10, 2) == 5.0
    assert m.bagi_aman(1, 0) is None
    assert m.bagi_aman("a", 2) is None
    assert m.bagi_aman(9, 3) == 3.0


def _ke_int(m):
    assert m.ke_int("42") == 42
    assert m.ke_int("-5") == -5
    assert m.ke_int("abc") == 0
    assert m.ke_int("abc", -1) == -1
    assert m.ke_int("3.5", 7) == 7


def _faktorial_rekursif(m):
    assert m.faktorial_rekursif(0) == 1
    assert m.faktorial_rekursif(1) == 1
    assert m.faktorial_rekursif(5) == 120


def _urutkan_skor(m):
    siswa = {"Budi": 80, "Ani": 80, "Citra": 90}
    assert m.urutkan_skor(siswa) == [("Citra", 90), ("Ani", 80), ("Budi", 80)]
    assert m.urutkan_skor({}) == []
    assert siswa == {"Budi": 80, "Ani": 80, "Citra": 90}


DAFTAR = [
    ("1. salam", _salam),
    ("2. jumlah_semua", _jumlah_semua),
    ("3. buat_profil", _buat_profil),
    ("4. terapkan", _terapkan),
    ("5. buat_penghitung", _penghitung),
    ("6. bagi_aman", _bagi_aman),
    ("7. ke_int", _ke_int),
    ("8. faktorial_rekursif", _faktorial_rekursif),
    ("9. urutkan_skor", _urutkan_skor),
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
