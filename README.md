# Belajar AI Engineer - Jalur Praktik

Proyek belajar bertahap yang mengikuti `Roadmap_Belajar_AI_Engineer.xlsx`.
Peta lengkap 24 minggu, modul, dan status: [ROADMAP.md](ROADMAP.md).

Kamu sekarang di **Modul 1: Python for AI Engineering (minggu 1-4)**. Semua latihan modul ini sudah siap dikerjakan.

## Struktur

```
modul_1_python_for_ai_engineering/
  minggu_01_fundamentals/          deliverable: Latihan Python dasar
    01_dasar/                      10 soal
    02_struktur_data/              10 soal
  minggu_02_functions_modules/     deliverable: CLI utility sederhana
    03_fungsi/                     9 soal
    04_file/                       8 soal
    05_modul_paket/                5 soal
    proyek_cli_buku_tugas/         7 soal + cli.py
  minggu_03_oop_quality/           deliverable: Model data tervalidasi
    06_oop/                        5 soal
    07_exception_type_hints/       5 soal
    08_pydantic/                   5 soal
    proyek_model_data/             5 cek
  minggu_04_async_api/             deliverable: REST API mini project
    09_decorator_generator/        5 soal
    10_async/                      4 soal
    11_fastapi_pytest/             latihan FastAPI + pytest asli
    proyek_rest_api/               REST API Katalog Buku + pytest
modul_2_machine_learning/        (ringkasan Excel, materi menyusul)
modul_3_llm_engineering/
modul_4_rag_engineering/
modul_5_ai_agent_engineering/
modul_6_production_ai_mlops/
modul_7_portfolio_interview/
```

Tiap folder topik berisi:

- `latihan.py` - soal + fungsi yang harus kamu isi (cari `TODO`)
- `cek.py` - tes otomatis, jangan diubah
- `jawaban.py` - kunci jawaban, buka kalau sudah mentok

## Cara menjalankan latihan

Dari PowerShell:

```powershell
cd D:\BelajarPython
.\.venv\Scripts\python.exe jalankan.py 01_dasar
```

Ganti `01_dasar` dengan folder lain, misalnya `06_oop`. Arti output:

- `[V] ... LULUS` - jawabanmu benar
- `[X] ... belum tepat` - jawaban ada tapi salah
- `[ ] ... belum dikerjakan` - masih `raise NotImplementedError`

Target: semua lulus (mis. `Skor: 10/10 lulus`).

Lihat kunci jawaban:

```powershell
.\.venv\Scripts\python.exe jalankan.py 01_dasar kunci
```

Tanpa pintasan (setara):

```powershell
.\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_01_fundamentals\01_dasar\latihan.py
```

## Urutan belajar yang disarankan

1. **Minggu 1:** `01_dasar` -> `02_struktur_data`
2. **Minggu 2:** `03_fungsi` -> `04_file` -> `05_modul_paket` -> `proyek_cli_buku_tugas`
3. **Minggu 3:** `06_oop` -> `07_exception_type_hints` -> `08_pydantic` -> `proyek_model_data`
4. **Minggu 4:** `09_decorator_generator` -> `10_async` -> `11_fastapi_pytest` -> `proyek_rest_api`

Setelah satu minggu selesai, update kolom Status di [ROADMAP.md](ROADMAP.md) lalu simpan:

```powershell
git add -A
git commit -m "selesai minggu 1"
```

## Mencoba CLI Buku Tugas (minggu 2)

```powershell
.\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_02_functions_modules\proyek_cli_buku_tugas\cli.py tambah "Belajar Python"
.\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_02_functions_modules\proyek_cli_buku_tugas\cli.py daftar
.\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_02_functions_modules\proyek_cli_buku_tugas\cli.py selesai 1
.\.venv\Scripts\python.exe modul_1_python_for_ai_engineering\minggu_02_functions_modules\proyek_cli_buku_tugas\cli.py hapus 1
```

Tambahkan `--jawaban` di akhir perintah untuk memakai kunci jawaban. Data tersimpan di `proyek_cli_buku_tugas\data\tugas.json`.

## pytest & FastAPI (minggu 4)

`11_fastapi_pytest` dan `proyek_rest_api` memakai pytest asli. Jalankan semua tes dari `D:\BelajarPython`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Atau satu folder saja, contoh `proyek_rest_api`:

```powershell
.\.venv\Scripts\python.exe -m pytest modul_1_python_for_ai_engineering\minggu_04_async_api\proyek_rest_api -q
```

Lihat hasil dengan kunci jawaban (harus `15 passed`):

```powershell
$env:APP_MODUL="jawaban_app"; .\.venv\Scripts\python.exe -m pytest -q; Remove-Item Env:APP_MODUL
```

Menjalankan server proyek REST API dan membuka dokumentasi interaktif:

```powershell
cd modul_1_python_for_ai_engineering\minggu_04_async_api\proyek_rest_api
..\..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload
```

Lalu buka `http://127.0.0.1:8000/docs` di browser. `Ctrl+C` untuk berhenti.

## VS Code

```powershell
code D:\BelajarPython
```

`Ctrl+Shift+P` -> `Python: Select Interpreter` -> `.venv\Scripts\python.exe`. Untuk menjalankan tes, buka Terminal di VS Code lalu pakai perintah yang sama seperti di atas.

## Library

`.venv` sudah berisi `pytest`, `pydantic`, `fastapi`, `uvicorn`, `httpx` (tercatat di `requirements.txt`). Kalau perlu pasang ulang di komputer lain:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Pasang library baru:

```powershell
.\.venv\Scripts\python.exe -m pip install nama-library
```
