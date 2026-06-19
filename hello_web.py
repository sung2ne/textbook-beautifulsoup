import requests
from bs4 import BeautifulSoup

URL = "https://quotes.toscrape.com"

response = requests.get(URL)
response.raise_for_status()  # 200이 아니면 예외 발생

soup = BeautifulSoup(response.text, "lxml")

quotes = soup.select("div.quote")
print(f"명언 {len(quotes)}개 발견\n")

for i, quote in enumerate(quotes, 1):
    text = quote.select_one("span.text").get_text(strip=True)
    author = quote.select_one("small.author").get_text(strip=True)
    print(f"{i:2}. {text}")
    print(f"    — {author}\n")
