from flask import Flask, render_template, request, jsonify, Response
import os
import csv
import ipaddress
import threading
from datetime import datetime
from math import isfinite
from pathlib import Path

from scripts.fetch_ipwho import get_network_data

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024

# Lokasi file CSV
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "network_data.csv"

# Mencegah penulisan CSV bersamaan
csv_lock = threading.Lock()

CSV_FIELDS = [
    "waktu_pengujian",
    "download_mbps",
    "upload_mbps",
    "ping_ms",
    "jitter_ms",
    "negara",
    "provinsi",
    "kota",
    "isp",
    "asn",
    "jenis_koneksi"
]


@app.route("/")
def home():
    return render_template("index.html")


# Endpoint pengukuran ping
@app.route("/api/ping")
def ping():
    return jsonify({
        "status": "success",
        "message": "NetCheck server is active"
    })


# Endpoint pengukuran download
@app.route("/api/download")
def download():
    size = request.args.get("size", default=5, type=int)
    size = max(1, min(size, 20))

    data = os.urandom(size * 1024 * 1024)

    return Response(
        data,
        mimetype="application/octet-stream",
        headers={"Cache-Control": "no-store"}
    )


# Endpoint pengukuran upload
@app.route("/api/upload", methods=["POST"])
def upload():
    data = request.get_data()

    return jsonify({
        "status": "success",
        "bytes_received": len(data)
    })


# Endpoint menyimpan hasil pengujian
@app.route("/api/save-result", methods=["POST"])
def save_result():
    result = request.get_json(silent=True)

    if not isinstance(result, dict):
        return jsonify({
            "status": "error",
            "message": "Data pengujian tidak valid."
        }), 400

    fields = [
        "download_mbps",
        "upload_mbps",
        "ping_ms",
        "jitter_ms"
    ]

    values = {}

    try:
        for field in fields:
            value = float(result[field])

            if not isfinite(value) or value < 0:
                raise ValueError

            values[field] = value

    except (KeyError, TypeError, ValueError):
        return jsonify({
            "status": "error",
            "message": "Nilai hasil pengujian tidak valid."
        }), 400

    # Ambil IP dari koneksi yang diterima Flask
    visitor_ip = request.remote_addr

    network_data = {}

    try:
        if visitor_ip:
            ip = ipaddress.ip_address(visitor_ip)

            # IPWho hanya dipanggil untuk IP publik
            if ip.is_global:
                network_data = get_network_data(visitor_ip)

    except ValueError:
        network_data = {}

    row = {
        "waktu_pengujian": datetime.now().astimezone().isoformat(),
        **values,
        "negara": network_data.get("negara"),
        "provinsi": network_data.get("provinsi"),
        "kota": network_data.get("kota"),
        "isp": network_data.get("isp"),
        "asn": network_data.get("asn"),
        "jenis_koneksi": network_data.get("jenis_koneksi")
    }

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with csv_lock:
        file_exists = DATA_FILE.exists() and DATA_FILE.stat().st_size > 0

        with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=CSV_FIELDS
            )

            if not file_exists:
                writer.writeheader()

            writer.writerow(row)

    return jsonify({
        "status": "success",
        "message": "Hasil pengujian berhasil disimpan."
    }), 201


if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )
