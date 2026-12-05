import os
import csv
import base64
from datetime import datetime
from flask import Flask, request, jsonify, send_from_directory

# Inisialisasi aplikasi Flask yang membaca file HTML/CSS/JS dari folder saat ini
app = Flask(__name__, static_folder='.', static_url_path='')

# Konfigurasi nama file dan folder penyimpanan data
FILE_CSV = 'data_absensi.csv'
FOLDER_TTD = 'signatures'

# Membuat folder penyimpanan tanda tangan otomatis jika belum ada
if not os.path.exists(FOLDER_TTD):
    os.makedirs(FOLDER_TTD)

# Membuat file CSV dengan header awal jika file belum ada
if not os.path.exists(FILE_CSV):
    with open(FILE_CSV, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Waktu', 'Nama Siswa', 'Kelas', 'Jenis Absensi', 'Status/Praktikum', 'File TTD'])


# 1. Rute utama untuk menampilkan index.html
@app.route('/')
def halaman_utama():
    return send_from_directory('.', 'index.html')


# 2. Rute API untuk menyimpan data absensi & tanda tangan dari script.js
@app.route('/api/absen', methods=['POST'])
def simpan_absensi():
    data = request.get_json()
    
    # Mengambil data dari frontend
    nama = data.get('nama', '').strip()
    kelas = data.get('kelas', '').strip()
    jenis = data.get('jenis', 'Harian')  # 'Harian' atau 'Praktikum'
    keterangan = data.get('keterangan', 'Hadir')
    ttd_base64 = data.get('ttd', '')

    # Validasi input dasar
    if not nama or not kelas:
        return jsonify({'status': 'error', 'pesan': 'Nama dan kelas wajib diisi!'}), 400

    waktu_sekarang = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    nama_file_ttd = '-'

    # Percabangan: Jika absensi praktikum atau ada tanda tangan yang dikirim
    if ttd_base64 and ',' in ttd_base64:
        # Memisahkan header 'data:image/png;base64,' dari isi data gambarnya
        header, encoded = ttd_base64.split(',', 1)
        data_gambar = base64.b64decode(encoded)
        
        # Membuat nama file unik berdasarkan waktu
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        nama_file_ttd = f"ttd_{nama.replace(' ', '_')}_{timestamp}.png"
        path_lengkap = os.path.join(FOLDER_TTD, nama_file_ttd)
        
        # Menyimpan gambar tanda tangan ke folder signatures/
        with open(path_lengkap, 'wb') as f:
            f.write(data_gambar)
    elif jenis == 'Praktikum':
        return jsonify({'status': 'error', 'pesan': 'Absensi praktikum wajib disertai tanda tangan!'}), 400

    # Menyimpan baris data baru ke file CSV (mode 'a' = append)
    with open(FILE_CSV, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([waktu_sekarang, nama, kelas, jenis, keterangan, nama_file_ttd])

    return jsonify({'status': 'sukses', 'pesan': 'Data absensi berhasil disimpan!'})


# 3. Rute API untuk membaca seluruh riwayat absensi
@app.route('/api/riwayat', methods=['GET'])
def ambil_riwayat():
    daftar_hadir = []
    
    # Perulangan untuk membaca setiap baris dari CSV
    with open(FILE_CSV, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for baris in reader:
            daftar_hadir.append(baris)
            
    return jsonify(daftar_hadir)


if __name__ == '__main__':
    print("Server AttendEase berjalan di http://127.0.0.1:5000")
    app.run(debug=True)
