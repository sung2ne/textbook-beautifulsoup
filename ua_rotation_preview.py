import random
import requests

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) ... Chrome/120.0.0.0 ...",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) ... Chrome/121.0.0.0 ...",
    "Mozilla/5.0 (X11; Linux x86_64) ... Firefox/122.0",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_2 like Mac OS X) ... Safari/604.1",
]


def random_ua_headers():
    return {"User-Agent": random.choice(USER_AGENTS)}


for url in ["https://quotes.toscrape.com", "https://books.toscrape.com"]:
    response = requests.get(url, headers=random_ua_headers())
    print(url, response.status_code)
