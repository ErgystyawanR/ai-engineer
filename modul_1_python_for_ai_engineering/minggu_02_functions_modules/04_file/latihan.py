r"""Level 04 - File (teks, CSV, JSON)

Cara pakai:
1. Isi setiap fungsi yang ada TODO di bawah ini (ganti baris raise NotImplementedError).
2. Jalankan dari folder D:\BelajarPython:
       .\.venv\Scripts\python.exe jalankan.py 04_file
3. Perbaiki sampai semua tes LULUS.
4. Baru lihat jawaban.py kalau sudah mentok.

Tips: semua fungsi menerima path (boleh str atau pathlib.Path) dan memakai encoding "utf-8".
"""


def tulis_teks(path, teks):
    """Tulis teks ke file di path (encoding utf-8), menimpa isi lama kalau ada.

    Contoh: tulis_teks("catatan.txt", "halo") -> isi file jadi "halo"
    """
    # TODO
    raise NotImplementedError


def baca_teks(path):
    """Baca seluruh isi file sebagai teks (encoding utf-8).

    Contoh: file berisi "halo" -> baca_teks(path) -> "halo"
    """
    # TODO
    raise NotImplementedError


def tambah_baris(path, baris):
    """Tambahkan satu baris ke akhir file (diakhiri newline). Buat file kalau belum ada.

    Contoh: tambah_baris(p, "satu") lalu tambah_baris(p, "dua") -> isi file "satu\ndua\n"
    """
    # TODO
    raise NotImplementedError


def hitung_baris(path):
    """Kembalikan banyak baris di file. File kosong -> 0.

    Contoh: isi "a\nb\nc\n" -> 3 ; isi "satu baris" -> 1
    """
    # TODO
    raise NotImplementedError


def tulis_csv(path, data):
    """Tulis list of dict ke file CSV dengan header nama,nilai.

    Contoh data: [{"nama": "Ani", "nilai": 90}, {"nama": "Budi", "nilai": 85}]
    """
    # TODO
    raise NotImplementedError


def baca_csv(path):
    """Baca file CSV berheader nama,nilai jadi list of dict.
    Nilai tiap kolom masih berupa teks (str).

    Contoh: baca_csv(p) -> [{"nama": "Ani", "nilai": "90"}, {"nama": "Budi", "nilai": "85"}]
    """
    # TODO
    raise NotImplementedError


def simpan_json(path, data):
    """Simpan data (list/dict/angka/teks) ke file JSON di path."""
    # TODO
    raise NotImplementedError


def muat_json(path):
    """Baca file JSON dan kembalikan datanya. Kalau file tidak ada, kembalikan None.

    Contoh: muat_json(p) -> {"nama": "Ani", "hobi": ["baca", "kode"]}
    """
    # TODO
    raise NotImplementedError


def cari_baris(path, kata):
    """Kembalikan list baris (tanpa newline) yang mengandung kata, tanpa peduli
    huruf besar/kecil.

    Contoh: isi file "Saya belajar Python\nBelajar coding\npython itu seru\n"
            cari_baris(p, "PYTHON") -> ["Saya belajar Python", "python itu seru"]
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
