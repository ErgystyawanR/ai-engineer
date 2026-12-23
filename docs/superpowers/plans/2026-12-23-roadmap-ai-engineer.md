# Penyesuaian Proyek dengan Roadmap AI Engineer - Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Proyek `D:\BelajarPython` mengikuti `Roadmap_Belajar_AI_Engineer.xlsx`, dengan Modul 1 (minggu 1-4) siap dikerjakan.

**Architecture:** Folder `modul_1_python_for_ai_engineering/minggu_01..04/<topik>/` berisi `latihan.py` + `cek.py` + `jawaban.py` (pola lama). Minggu 4 memakai pytest asli dengan `test_app.py` yang mengimpor `app` (atau `jawaban_app` lewat env `APP_MODUL`). Modul 2-7 hanya README dari Excel. `ROADMAP.md` = salinan Excel + kolom Folder & Status. `jalankan.py <folder> [kunci]` = pintasan menjalankan latihan.

**Tech Stack:** Python 3.14, stdlib, pytest, pydantic 2, fastapi, uvicorn, httpx. Git.

**Spec:** `docs/desain-roadmap.md`

## Global Constraints

- Semua file kode ASCII/UTF-8; output cek `[V]`/`[X]`/`[ ]`.
- Tiap `jawaban.py`/`jawaban_app.py` lulus semua (exit 0); tiap `latihan.py` kosong tidak lulus dan tidak error sintaks.
- Excel di Downloads tidak diubah; tidak ada dependensi di luar `requirements.txt`.
- Tes tidak bergantung urutan; data tes file di folder sementara.

## Review Focus

- `jalankan.py` menemukan folder topik dari nama saja, termasuk setelah dipindah.
- File tidak ada / kosong: `muat_katalog`, `muat_tugas`, `muat_json` -> `[]`/`None`; CSV CRLF; teks non-ASCII UTF-8.
- Batas validasi Pydantic: panjang min/max, `ge`/`le`, `gt`, pola kode `^[A-Z]{2}-\d{3}$`, nested + `min_length=1`.
- Exception: tipe yang benar (ValueError/TypeError/SaldoKurang/ValidationError), bukan sekadar "ada error".
- Async: `iscoroutinefunction`, `gather` benar-benar bersamaan (waktu < 0.6 dtk untuk 4 x 0.2 dtk), timeout menghentikan tugas.
- FastAPI: status 201/204/404/422, `PUT` mempertahankan id, data tersimpan ke file JSON.

---

### Task 1: Restrukturisasi + scaffold root

**Files:** `jalankan.py`, `requirements.txt`, `.gitignore`, `ROADMAP.md`, `README.md`, `modul_*/README.md`, `docs/desain-roadmap.md`

- [x] `git mv` 01..05 ke `modul_1_python_for_ai_engineering/minggu_01..02/...`; docstring path diperbarui ke `jalankan.py`.
- [x] `ROADMAP.md` (Panduan, Modul, 24 minggu + Folder + Status), README modul 1-7, README root baru.
- [x] Install `pytest pydantic fastapi uvicorn httpx` ke `.venv`.

### Task 2: Minggu 2 - `05_modul_paket`

- [x] 5 cek: luas_lingkaran (math), nama_hari & selisih_hari (datetime), pilih_acak (random.Random), kali_tiga (import `bantuan_ku`). Kunci 5/5; latihan 0/5 `[ ]`.

### Task 3: Minggu 3 - `06_oop`, `07_exception_type_hints`, `08_pydantic`, `proyek_model_data`

- [x] `06_oop`: Buku, RekeningBank, Hewan+Kucing, Keranjang (`__len__`), Suhu (`@property`, `@classmethod`) - 5 cek.
- [x] `07_exception_type_hints`: validasi_umur, ulang_teks, tarik (SaldoKurang), hitung_total & cari_nama (type hints dicek via `get_type_hints` + perilaku) - 5 cek.
- [x] `08_pydantic`: model Siswa, Produk, Pesanan (nested + total()), validasi_produk, produk_ke_json - 5 cek.
- [x] `proyek_model_data` (deliverable minggu 3): model Barang (pattern kode), harga_akhir, validasi_baris, ringkasan, simpan/muat_katalog - 5 cek.
- [x] Kunci 5/5 semua; latihan kosong tidak lulus.

### Task 4: Minggu 4 - `09_decorator_generator`, `10_async`

- [x] `09_decorator_generator`: hitung_mundur & potong_batch (generator), jumlah_kuadrat (genexp), decorator hitung_panggilan (`functools.wraps`), decorator ulang(kali) - 5 cek.
- [x] `10_async`: kali_dua_async, kumpulkan (`asyncio.gather`, cek waktu), jalankan_dengan_batas (`wait_for`), jumlah_bertahap - 4 cek.
- [x] Kunci 5/5 dan 4/4; latihan 0/5 dan 0/4 `[ ]`.

### Task 5: Minggu 4 - `11_fastapi_pytest` + `proyek_rest_api`

- [x] `11_fastapi_pytest`: app.py skeleton (TODO), test_app.py (7 tes: akar, list, buat+ambil, 422, 404, selesai, hapus), jawaban_app.py.
- [x] `proyek_rest_api` (deliverable minggu 4): app.py skeleton (muat, simpan, 5 endpoint, query `?penulis=`), test_app.py (8 tes), jawaban_app.py, README.md.
- [x] `pytest.ini` root (`testpaths`, `--import-mode=importlib`) supaya `python -m pytest -q` menjalankan kedua suite sekaligus; `test_app.py` memuat modul lewat `spec_from_file_location` (tidak bentrok nama `app`/`jawaban_app`).
- [x] Verifikasi: `APP_MODUL=jawaban_app python -m pytest -q` -> 15 passed; per folder -> 7 passed & 8 passed; skeleton `12 failed, 3 passed`; uvicorn + `/docs` + POST/GET `/buku` jalan (uvicorn ditambah ke `requirements.txt`).

### Task 6: Verifikasi penuh + commit

- [x] Semua 15 folder topik: kunci exit 0, latihan kosong exit 1 dengan `[ ]`/`[X]` wajar.
- [x] `jalankan.py` untuk semua nama folder; CLI Buku Tugas di path baru.
- [x] Commit git.
