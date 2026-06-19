import requests

try:
    response = requests.get("https://httpbin.org/delay/10", timeout=3)
    print(response.status_code)
except requests.Timeout:
    print("3초 초과로 타임아웃")
