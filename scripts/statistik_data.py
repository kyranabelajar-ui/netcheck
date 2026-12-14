import pandas as pd
from pathlib import Path

# Menentukan lokasi file
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "network_data_clean.csv"

# Membaca data hasil cleaning
data = pd.read_csv(DATA_FILE)

# Memilih kolom numerik
kolom_numerik = [
    "download_mbps",
    "upload_mbps",
    "ping_ms",
    "jitter_ms"
]

# Menghitung statistik deskriptif
statistik = data[kolom_numerik].describe()

# Menampilkan hasil
print("STATISTIK DESKRIPTIF NETCHECK")
print(statistik)
