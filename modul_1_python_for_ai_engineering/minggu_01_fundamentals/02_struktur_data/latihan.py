r"""Level 02 - Struktur Data (list, dict, tuple, set, comprehension)

Cara pakai:
1. Isi setiap fungsi yang ada TODO di bawah ini (ganti baris raise NotImplementedError).
2. Jalankan dari folder D:\BelajarPython:
       .\.venv\Scripts\python.exe jalankan.py 02_struktur_data
3. Perbaiki sampai semua tes LULUS.
4. Baru lihat jawaban.py kalau sudah mentok.
"""


def rata_rata(angka):
    """Kembalikan rata-rata dari list angka (hasilnya float). List kosong -> None.

    Contoh: rata_rata([1, 2, 3]) -> 2.0
    """
    # TODO
    raise NotImplementedError


def unik(daftar):
    """Kembalikan list berisi nilai unik, urutan kemunculan pertama dipertahankan.

    Contoh: unik([3, 1, 3, 2, 1]) -> [3, 1, 2]
    """
    # TODO
    raise NotImplementedError


def urutkan_nama(nama):
    """Kembalikan list nama terurut abjad tanpa peduli huruf besar/kecil.
    List asli tidak boleh berubah.

    Contoh: urutkan_nama(["budi", "Ani", "citra"]) -> ["Ani", "budi", "citra"]
    """
    # TODO
    raise NotImplementedError


def nilai_tertinggi(siswa):
    """siswa: dict {nama: skor}. Kembalikan nama dengan skor tertinggi.
    Kalau seri, pilih yang muncul pertama. Kalau dict kosong, kembalikan None.

    Contoh: nilai_tertinggi({"Ani": 80, "Budi": 90}) -> "Budi"
    """
    # TODO
    raise NotImplementedError


def gabung_dict(a, b):
    """Kembalikan dict baru berisi gabungan a dan b. Kalau kunci sama, nilai b menang.
    Dict a dan b tidak boleh berubah.

    Contoh: gabung_dict({"x": 1, "y": 2}, {"y": 9, "z": 3}) -> {"x": 1, "y": 9, "z": 3}
    """
    # TODO
    raise NotImplementedError


def kuadrat_genap(angka):
    """Kembalikan list kuadrat dari angka yang genap saja (pakai list comprehension).

    Contoh: kuadrat_genap([1, 2, 3, 4]) -> [4, 16]
    """
    # TODO
    raise NotImplementedError


def hitung_kata(kalimat):
    """Kembalikan dict {kata: jumlah kemunculan}. Huruf besar/kecil dianggap sama.
    Pisahkan kata berdasarkan spasi. Kalimat kosong -> {}.

    Contoh: hitung_kata("Halo halo dunia") -> {"halo": 2, "dunia": 1}
    """
    # TODO
    raise NotImplementedError


def transpose(matriks):
    """Kembalikan matriks transposenya (baris jadi kolom). Matriks kosong -> [].

    Contoh: transpose([[1, 2, 3], [4, 5, 6]]) -> [[1, 4], [2, 5], [3, 6]]
    """
    # TODO
    raise NotImplementedError


def cari_duplikat(daftar):
    """Kembalikan list nilai yang muncul lebih dari sekali, masing-masing sekali,
    urut sesuai kemunculan pertama nilai itu di daftar.

    Contoh: cari_duplikat([1, 2, 1, 3, 2]) -> [1, 2]
    """
    # TODO
    raise NotImplementedError


def kelompokkan_lulus(siswa, kkm):
    """siswa: dict {nama: skor}. Kembalikan dict {"lulus": [...], "tidak lulus": [...]}.
    Skor >= kkm masuk "lulus". Urutan nama mengikuti urutan di dict siswa.

    Contoh: kelompokkan_lulus({"Ani": 80, "Budi": 60}, 75)
            -> {"lulus": ["Ani"], "tidak lulus": ["Budi"]}
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
