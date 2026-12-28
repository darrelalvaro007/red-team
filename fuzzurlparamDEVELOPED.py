import requests
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

# Konfigurasi
BASE_URL = "https://maps.googleapis.com/maps/api/js/GeocodeService.Search"
API_KEY = "AIzaSyDcPXUg7QkPnzJnKigEOz_umPARE8-fZfQ"
TOKEN = "124421"
HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://visionbenefits.envolvehealth.com/",
    "Accept": "*/*"
}

# Membaca payload dari file
def load_payloads(filename="C:\\Users\\Darel\\dirbuster\\directory-list-2.3-medium.txt"):
    with open(filename, "r", encoding="utf-8", errors="ignore") as file:
        return [line.strip() for line in file if line.strip()]

# Bangun URL dengan payload
def build_url(payload):
    params = {
        "4s": "arizona",
        "8m2": "",
        "1s": "country",
        "2s": "USA",
        "9s": "en-US",
        "r_url": payload,
        "callback": "_xdc_._qki56y",
        "key": API_KEY,
        "token": TOKEN
    }
    return BASE_URL + "?" + urllib.parse.urlencode(params)

# Kirim request dan periksa hasil
def test_payload(payload):
    url = build_url(payload)
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10)
        # Hanya tampilkan jika status 200 dan respons mencurigakan (misalnya pendek)
        if resp.status_code == 200 and len(resp.text) < 100:
            print(f"[+] SUCCESS: {payload}")
            return payload
    except Exception as e:
        pass  # Abaikan error/timeout
    return None

# Main eksekusi
def main():
    payloads = load_payloads()
    print(f"[i] Testing {len(payloads)} payloads...")

    successful = []
    with ThreadPoolExecutor(max_workers=10) as executor:
        results = executor.map(test_payload, payloads)

    for result in results:
        if result:
            successful.append(result)

    print("\n[+] Payloads berhasil:")
    for s in successful:
        print(s)

if __name__ == "__main__":
    main()
