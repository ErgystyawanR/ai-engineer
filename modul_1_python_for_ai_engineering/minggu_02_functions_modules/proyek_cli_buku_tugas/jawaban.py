r"""Level 05 - Proyek Kecil: Buku Tugas (kunci jawaban)

Jalankan: .\.venv\Scripts\python.exe jalankan.py proyek_cli_buku_tugas kunci
"""

import json
from pathlib import Path


def muat_tugas(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []


def simpan_tugas(path, daftar):
    Path(path).write_text(
        json.dumps(daftar, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def tambah_tugas(path, judul):
    daftar = muat_tugas(path)
    id_baru = max((t["id"] for t in daftar), default=0) + 1
    tugas = {"id": id_baru, "judul": judul, "selesai": False}
    daftar.append(tugas)
    simpan_tugas(path, daftar)
    return tugas


def tandai_selesai(path, id_tugas):
    daftar = muat_tugas(path)
    for tugas in daftar:
        if tugas["id"] == id_tugas:
            tugas["selesai"] = True
            simpan_tugas(path, daftar)
            return True
    return False


def hapus_tugas(path, id_tugas):
    daftar = muat_tugas(path)
    sisa = [tugas for tugas in daftar if tugas["id"] != id_tugas]
    if len(sisa) == len(daftar):
        return False
    simpan_tugas(path, sisa)
    return True


def cari_tugas(path, kata):
    kata = kata.lower()
    return [tugas for tugas in muat_tugas(path) if kata in tugas["judul"].lower()]


def ringkasan(path):
    daftar = muat_tugas(path)
    selesai = sum(1 for tugas in daftar if tugas["selesai"])
    return f"{selesai} dari {len(daftar)} tugas selesai"


if __name__ == "__main__":
    import sys
    from cek import jalankan
    jalankan(sys.modules[__name__])
