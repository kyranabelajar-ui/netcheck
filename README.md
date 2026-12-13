# NetCheck – Internet Speed & Network Analyzer

## 1. Deskripsi Project

NetCheck merupakan aplikasi berbasis web yang digunakan untuk mengukur kecepatan koneksi internet antara perangkat pengunjung dan server NetCheck.

Aplikasi ini menggunakan Flask sebagai backend dan JavaScript untuk menjalankan proses pengukuran melalui browser.

Hasil pengujian disimpan dalam format CSV untuk keperluan pencatatan dan analisis data.

## 2. Fitur yang Telah Dibuat

- Pengukuran waktu respons HTTP (ping).
- Pengukuran kecepatan download.
- Pengukuran kecepatan upload.
- Perhitungan jitter berdasarkan perubahan waktu respons HTTP.
- Pengambilan informasi jaringan menggunakan API publik IPWho.
- Penyimpanan hasil pengujian ke file CSV.

## 3. Teknologi dan Dependencies

- Python
- Flask
- Pandas
- Requests
- Python-dotenv
- HTML
- CSS
- JavaScript
- Git dan GitHub
- IPWho API

## 4. Struktur Project

```text
netcheck/
├── app.py
├── config/
├── data/
│   └── network_data.csv
├── logs/
├── requirements.txt
├── scripts/
│   └── fetch_ipwho.py
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── speedtest.js
├── templates/
│   └── index.html
├── .env
└── .gitignore
```

## 5. Instalasi dan Menjalankan Project

### Membuat Virtual Environment

```bash
python3 -m venv venv
```

### Mengaktifkan Virtual Environment

```bash
source venv/bin/activate
```

### Menginstal Dependencies

```bash
pip install -r requirements.txt
```

### Mengatur API Key

Buat file `.env` dan isi dengan:

```text
IPWHO_API_KEY=isi_api_key_anda
```

Jangan mengunggah file `.env` ke repository publik.

### Menjalankan Aplikasi

```bash
python app.py
```

Buka browser dan akses:

```text
http://127.0.0.1:5000
```

## 6. Endpoint Aplikasi

| Endpoint | Fungsi |
|---|---|
| `/` | Menampilkan halaman utama |
| `/api/ping` | Menguji respons HTTP server |
| `/api/download` | Menyediakan data untuk pengujian download |
| `/api/upload` | Menerima data untuk pengujian upload |
| `/api/save-result` | Menyimpan hasil pengujian ke CSV |

## 7. Penyimpanan Data

Hasil pengujian disimpan dalam file:

`data/network_data.csv`

Data mencakup waktu pengujian, kecepatan download, kecepatan upload, ping, jitter, serta informasi jaringan yang berhasil diperoleh dari API IPWho.

## 8. Catatan Pengukuran

Pengukuran dilakukan antara browser pengunjung dan server NetCheck.

Hasil pengukuran dipengaruhi oleh kondisi jaringan pengunjung, perangkat, jalur koneksi, lokasi server, dan beban server.

Pengujian melalui localhost hanya mengukur komunikasi lokal antara browser dan server pada perangkat yang sama, sehingga tidak dapat dianggap sebagai hasil pengukuran kecepatan internet sebenarnya.

## 9. Status Pengembangan

Project masih dalam tahap pengembangan. Deployment online, Cron Job, backup, archiving, dashboard, dan Git Hook akan dikembangkan dan diuji pada tahap berikutnya.

## 10. Repository

GitHub: https://github.com/kyranabelajar-ui/netcheck
