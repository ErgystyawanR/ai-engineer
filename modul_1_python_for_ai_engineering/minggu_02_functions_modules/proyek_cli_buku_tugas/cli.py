r"""Terminal untuk proyek Buku Tugas (proyek_cli_buku_tugas, minggu 2).

Contoh (jalankan dari D:\BelajarPython):
    .\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_02_functions_modules\proyek_cli_buku_tugas\cli.py tambah "Belajar Python"
    .\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_02_functions_modules\proyek_cli_buku_tugas\cli.py daftar
    .\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_02_functions_modules\proyek_cli_buku_tugas\cli.py selesai 1
    .\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_02_functions_modules\proyek_cli_buku_tugas\cli.py hapus 1
    .\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_02_functions_modules\proyek_cli_buku_tugas\cli.py cari belajar

Tambahkan --jawaban di akhir perintah untuk memakai jawaban.py.
"""

import sys
from pathlib import Path

BERKAS = Path(__file__).resolve().parent / "data" / "tugas.json"


def tampilkan(daftar):
    if not daftar:
        print("(belum ada tugas)")
        return
    for t in daftar:
        tanda = "x" if t["selesai"] else " "
        print(f"[{tanda}] {t['id']}. {t['judul']}")


def main():
    argumen = sys.argv[1:]
    pakai_jawaban = "--jawaban" in argumen
    argumen = [a for a in argumen if a != "--jawaban"]
    if not argumen or argumen[0] in ("-h", "--help", "bantuan"):
        print(__doc__)
        return
    if pakai_jawaban:
        import jawaban as modul
    else:
        import latihan as modul

    perintah, sisa = argumen[0], argumen[1:]
    BERKAS.parent.mkdir(parents=True, exist_ok=True)
    try:
        if perintah == "tambah":
            if not sisa:
                print('Contoh: tambah "Belajar Python"')
                return
            t = modul.tambah_tugas(BERKAS, " ".join(sisa))
            print(f"Ditambah: [{t['id']}] {t['judul']}")
        elif perintah == "daftar":
            tampilkan(modul.muat_tugas(BERKAS))
            print(modul.ringkasan(BERKAS))
        elif perintah in ("selesai", "hapus"):
            if not sisa or not sisa[0].isdigit():
                print(f"Contoh: {perintah} 1")
                return
            id_tugas = int(sisa[0])
            if perintah == "selesai":
                berhasil = modul.tandai_selesai(BERKAS, id_tugas)
            else:
                berhasil = modul.hapus_tugas(BERKAS, id_tugas)
            if berhasil:
                print(f"Berhasil {perintah} tugas nomor {id_tugas}")
            else:
                print(f"Tugas nomor {id_tugas} tidak ditemukan")
        elif perintah == "cari":
            tampilkan(modul.cari_tugas(BERKAS, " ".join(sisa)))
        else:
            print(f"Perintah tidak dikenal: {perintah}")
            print(__doc__)
    except NotImplementedError:
        print("Fungsi yang dibutuhkan belum dikerjakan di latihan.py.")
        print("Selesaikan latihan.py dulu, atau tambahkan --jawaban.")


if __name__ == "__main__":
    main()
