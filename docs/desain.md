# Desain: Ekosistem Belajar Python

- **Tujuan:** tempat belajar Python bertahap di `D:\BelajarPython`, tiap latihan dicek otomatis.
- **Bukan tujuan:** materi web/data/framework, library eksternal, video atau teori panjang. Semua latihan cukup pakai pustaka bawaan Python.
- **Pendekatan yang dipilih:** folder bertingkat, tiap folder punya `latihan.py` (soal + TODO), `cek.py` (tes), `jawaban.py` (acuan). Keduanya menjalankan cek yang sama.
  - Ditolak: pytest (menambah dependensi yang belum perlu), satu file raksasa (progres susah dilihat).
- **Isi:** `01_dasar`, `02_struktur_data`, `03_fungsi`, `04_file`, `05_project_kecil`, `.venv`, README, `.vscode`.
- **Cara pakai:** isi `latihan.py`, jalankan dengan `.venv\Scripts\python.exe`, kejar `Skor: N/N lulus`.
