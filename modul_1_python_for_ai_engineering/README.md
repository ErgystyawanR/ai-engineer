# Modul 1 - Python for AI Engineering (minggu 1-4)

Target modul: mampu membuat REST API Python yang teruji dan siap diintegrasikan dengan AI.
Semua latihan modul ini sudah siap dikerjakan. Peta lengkap: [ROADMAP.md](../ROADMAP.md).

## Urutan belajar

| Minggu | Folder | Materi | Deliverable |
|---|---|---|---|
| 1 | `minggu_01_fundamentals/` | Syntax, data types, collections, control flow | Latihan Python dasar (`01_dasar`, `02_struktur_data`) |
| 2 | `minggu_02_functions_modules/` | Functions, scope, modules, packages, virtual environment | CLI utility sederhana (`03_fungsi`, `04_file`, `05_modul_paket`, `proyek_cli_buku_tugas`) |
| 3 | `minggu_03_oop_quality/` | Class, inheritance, exceptions, type hints, Pydantic | Model data tervalidasi (`06_oop`, `07_exception_type_hints`, `08_pydantic`, `proyek_model_data`) |
| 4 | `minggu_04_async_api/` | Generators, decorators, async/await, FastAPI, Pytest | REST API mini project (`09_decorator_generator`, `10_async`, `11_fastapi_pytest`, `proyek_rest_api`) |

## Pola tiap folder topik

- `latihan.py` - soal + fungsi yang harus kamu isi (cari `TODO`)
- `cek.py` - tes otomatis, jangan diubah
- `jawaban.py` - kunci jawaban, buka kalau sudah mentok

Jalankan dari `D:\BelajarPython`:

```powershell
.\.venv\Scripts\python.exe jalankan.py 01_dasar
.\.venv\Scripts\python.exe jalankan.py 01_dasar kunci
```

Khusus minggu 4, `11_fastapi_pytest` dan `proyek_rest_api` memakai pytest asli dan FastAPI.
Jalankan semua tes minggu 4 dari `D:\BelajarPython`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
$env:APP_MODUL="jawaban_app"; .\.venv\Scripts\python.exe -m pytest -q; Remove-Item Env:APP_MODUL
```

Lihat cara lengkap (termasuk menjalankan server dan melihat kunci) di [README utama](../README.md).
