# Desain: Penyesuaian Proyek dengan Roadmap AI Engineer

- **Tujuan:** proyek `D:\BelajarPython` mengikuti `Roadmap_Belajar_AI_Engineer.xlsx`, mulai dari fase awal Python (Modul 1: Python for AI Engineering, minggu 1-4).
- **Keputusan yang disetujui:** opsi A - seluruh minggu 1-4 disiapkan sekarang; modul 2-7 cukup README ringkasan dari Excel.
- **Struktur:** `modul_1_python_for_ai_engineering/minggu_01..04/<topik>/` dengan pola `latihan.py` + `cek.py` + `jawaban.py`; folder lama dipindah (git mv) ke posisi barunya.
  - Minggu 1: `01_dasar`, `02_struktur_data` (deliverable: Latihan Python dasar)
  - Minggu 2: `03_fungsi`, `04_file`, `05_modul_paket`, `proyek_cli_buku_tugas` (deliverable: CLI utility sederhana)
  - Minggu 3: `06_oop`, `07_exception_type_hints`, `08_pydantic`, `proyek_model_data` (deliverable: Model data tervalidasi)
  - Minggu 4: `09_decorator_generator`, `10_async`, `11_fastapi_pytest`, `proyek_rest_api` (deliverable: REST API mini project)
- **Minggu 4 pakai pytest asli** (`test_app.py`, env `APP_MODUL=jawaban_app` untuk mengetes kunci), bukan `cek.py`.
- **Library baru di `.venv`:** pytest, pydantic, fastapi, uvicorn, httpx (dicatat di `requirements.txt`).
- **Pintasan:** `jalankan.py <nama_folder> [kunci]` agar path panjang tidak perlu diketik.
- **Status & peta:** `ROADMAP.md` (salinan Excel + kolom Folder & Status). File Excel di Downloads tidak diubah.
