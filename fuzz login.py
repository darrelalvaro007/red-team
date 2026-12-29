import requests

url = "http://localhost/dvwa/login.php"   # ganti dengan target lab
headers = {
    "User-Agent": "Mozilla/5.0",
    "Content-Type": "multipart/form-data; boundary=----boundary",
}

with open("C:\\Users\\Darel\\dalfox\\payload1.txt", "r", encoding="utf-8") as f:
    payloads = [line.strip() for line in f if line.strip()]

for payload in payloads:
    data = (
        "------boundary\r\n"
        f'Content-Disposition: form-data; name="username"\r\n\r\n'
        f"{payload}\r\n"
        "------boundary--\r\n"
    )
    
    try:
        resp = requests.post(url, headers=headers, data=data, timeout=10)
        body = resp.text.lower()

        # hanya tampilkan payload yg "diterima"
        if (
            resp.status_code == 200
            and "request rejected" not in body
            and "error" not in body
        ):
            print(f"[+] Payload diterima: {payload}")
    except:
        # diamkan saja kalau error (tidak print apa pun)
        pass
 
