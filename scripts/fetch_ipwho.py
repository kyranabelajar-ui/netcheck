import os
import requests
from dotenv import load_dotenv

load_dotenv("/home/kirana/netcheck/.env")

API_KEY = os.getenv("IPWHO_API_KEY")


def get_network_data(visitor_ip):
    """Mengambil informasi jaringan berdasarkan IP pengunjung."""

    if not API_KEY:
        print("API KEY tidak ditemukan.")
        return {}

    if not visitor_ip:
        return {}

    url = f"https://api.ipwho.org/ip/{visitor_ip}"

    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()
        result = response.json()

        if not result.get("success"):
            return {}

        data = result.get("data", {})
        geo = data.get("geoLocation") or {}
        connection = data.get("connection") or {}

        return {
            "negara": geo.get("country"),
            "provinsi": geo.get("region"),
            "kota": geo.get("city"),
            "isp": connection.get("isp"),
            "asn": connection.get("asn_number"),
            "jenis_koneksi": connection.get("connection_type")
        }

    except requests.exceptions.RequestException as error:
        print("Gagal mengambil data IPWho:", error)
        return {}
