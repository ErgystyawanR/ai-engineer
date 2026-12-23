# Belajar Python

Folder belajar Python bertahap. Setiap latihan punya tes otomatis, jadi kamu langsung tahu benar atau salah.

## Struktur

| Folder | Materi |
|---|---|
| `01_dasar` | variabel, angka, teks, if, loop |
| `02_struktur_data` | list, dict, tuple, set, comprehension |
| `03_fungsi` | argumen, `*args`/`**kwargs`, lambda, closure, error, rekursi |
| `04_file` | baca/tulis teks, CSV, JSON, cari di file |
| `05_project_kecil` | proyek Buku Tugas (gabungan semua materi) |

Isi tiap folder:

- `latihan.py` - soal + fungsi yang harus kamu isi (cari `TODO`)
- `cek.py` - tes otomatis (jangan diubah)
- `jawaban.py` - kunci jawaban, buka kalau sudah mentok

## Cara menjalankan

Buka PowerShell, lalu:

```powershell
cd D:\BelajarPython
.\.venv\Scripts\python.exe 01_dasar\latihan.py
```

Ganti `01_dasar` dengan folder lain. Arti output:

- `[V] ... LULUS` - jawabanmu benar
- `[X] ... belum tepat` - jawaban ada tapi salah
- `[ ] ... belum dikerjakan` - masih `raise NotImplementedError`

Target: semua lulus (mis. `Skor: 10/10 lulus`).

Mau aktivasi venv dulu (opsional):

```powershell
.\.venv\Scripts\Activate.ps1
python 01_dasar\latihan.py
```

Kalau `Activate.ps1` diblokir kebijakan Windows, cukup pakai cara pertama (tanpa aktivasi).

Lihat kunci jawaban:

```powershell
.\.venv\Scripts\python.exe 01_dasar\jawaban.py
```

## Proyek kecil Buku Tugas (05)

```powershell
.\.venv\Scripts\python.exe 05_project_kecil\latihan.py
.\.venv\Scripts\python.exe 05_project_kecil\cli.py tambah "Belajar Python"
.\.venv\Scripts\python.exe 05_project_kecil\cli.py daftar
.\.venv\Scripts\python.exe 05_project_kecil\cli.py selesai 1
.\.venv\Scripts\python.exe 05_project_kecil\cli.py hapus 1
.\.venv\Scripts\python.exe 05_project_kecil\cli.py daftar --jawaban
```

Data CLI tersimpan di `05_project_kecil\data\tugas.json` (tidak ikut git).

## VS Code

```powershell
code D:\BelajarPython
```

1. `Ctrl+Shift+P` lalu pilih `Python: Select Interpreter` -> `.venv\Scripts\python.exe`
2. Buka file latihan, klik tombol Run di kanan atas.

## Memasang library tambahan

```powershell
.\.venv\Scripts\python.exe -m pip install nama-library
```

Semua latihan di sini hanya memakai pustaka bawaan Python, jadi belum perlu install apa pun.

## Progres

- [ ] `01_dasar`
- [ ] `02_struktur_data`
- [ ] `03_fungsi`
- [ ] `04_file`
- [ ] `05_project_kecil`

## Git

Simpan pekerjaanmu sesekali:

```powershell
git add -A
git commit -m "selesai 01_dasar"
```
