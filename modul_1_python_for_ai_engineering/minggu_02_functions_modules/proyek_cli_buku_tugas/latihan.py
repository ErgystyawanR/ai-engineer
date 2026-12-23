r"""Level 05 - Proyek Kecil: Buku Tugas

Proyek ini menggabungkan semua materi: fungsi, list, dict, file JSON, error handling.

Data disimpan di satu file JSON berisi list tugas. Tiap tugas berbentuk:
    {"id": 1, "judul": "Belajar Python", "selesai": False}

Langkah:
1. Isi semua fungsi TODO di bawah.
2. Jalankan:  .\.venv\Scripts\python.exe jalankan.py proyek_cli_buku_tugas
3. Setelah semua LULUS, coba lewat terminal:
       .\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_02_functions_modules\proyek_cli_buku_tugas\cli.py tambah "Belajar Python"
       .\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_02_functions_modules\proyek_cli_buku_tugas\cli.py daftar
       .\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_02_functions_modules\proyek_cli_buku_tugas\cli.py selesai 1
       .\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_02_functions_modules\proyek_cli_buku_tugas\cli.py hapus 1

Butuh bantuan? Lihat jawaban.py, atau jalankan cli.py dengan --jawaban.
"""


def muat_tugas(path):
    """Baca file JSON di path dan kembalikan list tugas.
    Kalau file belum ada, kembalikan list kosong [].
    """
    # TODO
    raise NotImplementedError


def simpan_tugas(path, daftar):
    """Simpan list tugas ke file JSON di path."""
    # TODO
    raise NotImplementedError


def tambah_tugas(path, judul):
    """Tambah tugas baru berjudul judul dengan selesai=False.
    id tugas baru = id terbesar yang ada + 1 (kalau belum ada tugas, mulai dari 1).
    Simpan ke file, lalu kembalikan dict tugas yang baru dibuat.

    Contoh: tambah_tugas(p, "Belajar Python") -> {"id": 1, "judul": "Belajar Python", "selesai": False}
    """
    # TODO
    raise NotImplementedError


def tandai_selesai(path, id_tugas):
    """Cari tugas dengan id id_tugas, ubah selesai jadi True, lalu simpan.
    Kembalikan True kalau ketemu, False kalau tidak ada (file tidak berubah).
    """
    # TODO
    raise NotImplementedError


def hapus_tugas(path, id_tugas):
    """Hapus tugas dengan id id_tugas, lalu simpan.
    Kembalikan True kalau ketemu dan terhapus, False kalau tidak ada.
    """
    # TODO
    raise NotImplementedError


def cari_tugas(path, kata):
    """Kembalikan list tugas yang judulnya mengandung kata (tanpa peduli huruf besar/kecil)."""
    # TODO
    raise NotImplementedError


def ringkasan(path):
    """Kembalikan teks "<jumlah selesai> dari <jumlah semua> tugas selesai".

    Contoh: ada 3 tugas dan 1 sudah selesai -> "1 dari 3 tugas selesai"
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
