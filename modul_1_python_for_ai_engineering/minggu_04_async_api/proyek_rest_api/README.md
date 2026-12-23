# Proyek Minggu 4 - REST API Katalog Buku

Deliverable minggu 4: REST API mini project (FastAPI + Pydantic + file JSON + pytest).

| File | Isi |
|---|---|
| `app.py` | yang kamu kerjakan (isi semua `TODO`) |
| `test_app.py` | tes pytest, jangan diubah |
| `jawaban_app.py` | kunci jawaban |
| `data/buku.json` | data saat server dijalankan manual (tidak ikut git) |

## Endpoint

| Method | Path | Hasil |
|---|---|---|
| GET | `/buku` | list buku; bisa ditambah `?penulis=nama` (tanpa peduli huruf besar/kecil) |
| GET | `/buku/{id}` | satu buku, 404 kalau tidak ada |
| POST | `/buku` | tambah buku, 201, id naik mulai 1, 422 kalau data tidak valid |
| PUT | `/buku/{id}` | ganti data buku, 200, 404 kalau tidak ada |
| DELETE | `/buku/{id}` | hapus buku, 204, 404 kalau tidak ada |

## Menjalankan tes

Dari `D:\BelajarPython`:

```powershell
.\.venv\Scripts\python.exe -m pytest modul_1_python_for_ai_engineering\minggu_04_async_api\proyek_rest_api -q
```

Tes dengan kunci jawaban (semua harus lulus):

```powershell
$env:APP_MODUL="jawaban_app"; .\.venv\Scripts\python.exe -m pytest modul_1_python_for_ai_engineering\minggu_04_async_api\proyek_rest_api -q; Remove-Item Env:APP_MODUL
```

## Mencoba server secara manual

Dari folder ini:

```powershell
..\..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload
```

Lalu buka `http://127.0.0.1:8000/docs` untuk mencoba endpoint lewat browser. `Ctrl+C` untuk berhenti.
