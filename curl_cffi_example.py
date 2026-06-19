from curl_cffi import requests

# Chrome처럼 TLS 핸드셰이크
response = requests.get("https://target-site.com", impersonate="chrome120")
print(response.status_code)
