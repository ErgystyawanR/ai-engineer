# Belajar Python Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ekosistem belajar Python bertahap di `D:\BelajarPython` dengan latihan yang dicek otomatis.

**Architecture:** Tiap level satu folder berisi `latihan.py` (soal + TODO), `cek.py` (daftar tes + runner `jalankan(modul)`), `jawaban.py` (implementasi acuan). Keduanya menjalankan `cek.jalankan` lewat blok `if __name__ == "__main__"`, jadi tes yang sama menilai jawaban siswa dan kunci. Level 05 menambah `cli.py` untuk mencoba proyek lewat terminal.

**Tech Stack:** Python 3.14 stdlib saja (venv tanpa dependensi), Git, VS Code settings.

**Spec:** `docs/desain.md`

## Global Constraints

- Hanya pustaka bawaan Python; tanpa dependensi eksternal.
- Semua file kode ASCII, encoding UTF-8, output `[V]`/`[X]`/`[ ]` tanpa karakter non-ASCII.
- `cek.py` tidak mengubah file proyek; data uji file memakai `tempfile.TemporaryDirectory`.
- Setiap `jawaban.py` keluar dengan kode 0 (`Skor: N/N lulus`); setiap `latihan.py` yang belum diisi keluar dengan kode 1 dengan semua item `[ ]`.

## Review Focus

- `cek.py` level 04/05 tidak boleh bergantung pada fungsi siswa lain yang belum dikerjakan (tes tulis file sendiri).
- Nilai batas: `nilai_huruf` di 85/75/65/55 dan 0/100, `kelompokkan_lulus` skor == kkm, seri `nilai_tertinggi` ambil yang pertama.
- Path boleh `str` atau `Path`, encoding UTF-8 (termasuk teks non-ASCII).
- CSV bergaya CRLF tetap terbaca; JSON file tidak ada -> `None`; `muat_tugas` file tidak ada -> `[]`.
- `tambah_tugas` setelah hapus tetap memakai id terbesar + 1; `tandai_selesai`/`hapus_tugas` id tidak ada -> `False` tanpa mengubah file.

---

### Task 1: Scaffold root

**Files:** `README.md`, `.gitignore`, `.vscode/settings.json`, `.venv/`, `docs/desain.md`

- [x] Buat README (struktur, cara jalankan, CLI, VS Code, progres), `.gitignore`, settings VS Code.
- [x] `python -m venv .venv` -> `.venv\Scripts\python.exe --version` = `Python 3.14.7`.

### Task 2-5: Level 01-04

**Files per level:** `<level>/latihan.py`, `<level>/cek.py`, `<level>/jawaban.py`

- [x] 01_dasar: 10 tugas (sapa, luas, ganjil/genap, jumlah, faktorial, balik teks, vokal, nilai huruf, fizzbuzz, tabel kali).
- [x] 02_struktur_data: 10 tugas (rata_rata, unik, urutkan_nama, nilai_tertinggi, gabung_dict, kuadrat_genap, hitung_kata, transpose, cari_duplikat, kelompokkan_lulus).
- [x] 03_fungsi: 9 tugas (salam default, *args, **kwargs, terapkan, closure penghitung, bagi_aman, ke_int, faktorial rekursif, urutkan_skor).
- [x] 04_file: 8 cek (tulis/baca teks, tambah baris, hitung baris, tulis CSV, baca CSV, simpan/muat JSON, cari baris).
- [x] Verifikasi: `jawaban.py` 10/10, 10/10, 9/9, 8/8 (exit 0); `latihan.py` 0/N semua `[ ]` (exit 1).

### Task 6: Level 05 proyek Buku Tugas + CLI

**Files:** `05_project_kecil/latihan.py`, `cek.py`, `jawaban.py`, `cli.py`

- [x] 7 fungsi: muat_tugas, simpan_tugas, tambah_tugas, tandai_selesai, hapus_tugas, cari_tugas, ringkasan.
- [x] `cli.py`: perintah `tambah`, `daftar`, `selesai`, `hapus`, `cari`, flag `--jawaban`, data di `05_project_kecil/data/tugas.json`.
- [x] Verifikasi: `jawaban.py` 7/7 (exit 0), `latihan.py` 0/7 (exit 1); alur CLI `tambah -> daftar -> selesai -> cari -> hapus -> id tidak ada` benar; CLI dengan latihan kosong memberi pesan belum dikerjakan.
