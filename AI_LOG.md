Tools AI yang saya gunakan
- Google Gemini (sebagai asisten belajar, referensi pembuatan backend Python, dan bantuan debugging).
Tujuan Penggunaan AI
- Menanyakan kesalahan code yang saya buat
- Membantu memahami saat kebingungan
- membantu mengatasi error saat di uji coba
-  Membantu menyusun server backend Python (`app.py`) dengan Flask agar data absensi dan tanda tangan tersimpan ke file CSV dan folder gambar.
3. Contoh Prompt yang Digunakan
> *"Saya membuat projek AttendEase (aplikasi berbasis web yang digunakan untuk mencatat dan mengelola absensi siswa dan absensi praktikum disertai ttd). Cara menambahkan app.py, lalu nantinya diisi apa?"*

4. Pembagian Pengerjaan
- Dikerjakan Sendiri:
  - Merancang tampilan web (`index.html`), desain (`style.css`), daftar 37 siswa XI TKJ 2, kotak tanda tangan, serta fitur ekspor Excel/PDF di `script.js`.
- Dibantu AI:
  - Pembuatan kode backend `app.py` (Flask) untuk menyimpan data ke `data_absensi.csv` dan folder `signatures/`.
  - Penambahan fungsi `kirimKePython()` di `script.js`.

5. Modifikasi & Verifikasi
- Modifikasi: Menyesuaikan nama variabel pengiriman data di `script.js` agar cocok dengan ID form di `index.html`, serta menyesuaikan perintah `uv run --with flask app.py` di terminal.
- Verifikasi: Menguji pengiriman data lewat browser (`http://127.0.0.1:5000`) dan terminal PowerShell, lalu mengecek langsung isi `data_absensi.csv` dan file `.png` di folder `signatures/`.

6. Pelajaran yang Didapat
- Memahami cara JavaScript mengirim data format JSON ke server Python Flask dan cara Python menyimpan file gambar biner (`'wb'`).
