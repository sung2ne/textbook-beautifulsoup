import csv
import requests
import time
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com"
all_quotes = []
page = 1

while True:
    response = requests.get(f"{BASE_URL}/page/{page}/")
    soup = BeautifulSoup(response.text, "lxml")
    quotes = soup.select("div.quote")
    if not quotes:
        break
    for q in quotes:
        all_quotes.append({
            "text": q.select_one("span.text").get_text(strip=True),
            "author": q.select_one("small.author").get_text(strip=True),
        })
    page += 1
    time.sleep(1)

# CSV 저장
with open("quotes.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["text", "author"])
    writer.writeheader()
    writer.writerows(all_quotes)

print(f"quotes.csv에 {len(all_quotes)}개 저장 완료")
