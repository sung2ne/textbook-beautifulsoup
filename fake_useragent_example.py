import requests
from fake_useragent import UserAgent

ua = UserAgent()

for _ in range(3):
    headers = {"User-Agent": ua.random}
    response = requests.get("https://httpbin.org/headers", headers=headers)
    print(response.json()["headers"]["User-Agent"])
