from curl_cffi import requests

# Chrome 120처럼 TLS 핸드셰이크
response = requests.get(
    "https://cloudflare-protected-site.com",
    impersonate="chrome120",
)
print(response.status_code)
print(response.text[:500])
