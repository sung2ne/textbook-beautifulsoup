import requests
from bs4 import BeautifulSoup
import time

BASE_URL = "https://quotes.toscrape.com"

all_quotes = []
page = 1

while True:
    url = f"{BASE_URL}/page/{page}/"
    print(f"수집 중: {url}")

    response = requests.get(url)
    if response.status_code != 200:
        break

    soup = BeautifulSoup(response.text, "lxml")
    quotes = soup.select("div.quote")

    # 명언이 없는 페이지면 끝
    if not quotes:
        break

    for quote in quotes:
        all_quotes.append({
            "text": quote.select_one("span.text").get_text(strip=True),
            "author": quote.select_one("small.author").get_text(strip=True),
        })

    page += 1
    time.sleep(1)  # 매너있게 요청 간격 유지

print(f"\n총 {len(all_quotes)}개 명언 수집 완료")
print(f"마지막 명언: {all_quotes[-1]['text'][:50]}...")
