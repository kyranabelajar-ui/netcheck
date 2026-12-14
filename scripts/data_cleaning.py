import pandas as pd
from pathlib import Path

# Menentukan lokasi folder dan file
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "network_data.csv"
OUTPUT_FILE = BASE_DIR / "data" / "network_data_clean.csv"

# Membaca data asli
data = pd.read_csv(DATA_FILE)

# Menghapus kolom yang seluruh nilainya kosong
data = data.dropna(axis=1, how="all")

# Mengubah kolom waktu menjadi datetime
data["waktu_pengujian"] = pd.to_datetime(
    data["waktu_pengujian"],
    errors="coerce"
)

# Memastikan kolom pengukuran bertipe numerik
kolom_numerik = [
    "download_mbps",
    "upload_mbps",
    "ping_ms",
    "jitter_ms"
]

for kolom in kolom_numerik:
    data[kolom] = pd.to_numeric(data[kolom], errors="coerce")

# Menyimpan hasil cleaning ke file baru
data.to_csv(OUTPUT_FILE, index=False)

# Menampilkan hasil
print("Proses cleaning selesai!")
print("Ukuran data setelah cleaning:", data.shape)
print("\nJumlah nilai kosong setelah cleaning:")
print(data.isnull().sum())
print("\nData hasil cleaning disimpan di:", OUTPUT_FILE)
