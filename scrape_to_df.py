import requests
import pandas as pd
from bs4 import BeautifulSoup


def scrape_quotes(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, "lxml")

    quotes = []
    for q in soup.select("div.quote"):
        quotes.append({
            "text": q.select_one("span.text").get_text(strip=True),
            "author": q.select_one("small.author").get_text(strip=True),
            "tags": [t.get_text() for t in q.select("a.tag")],
            "scraped_at": pd.Timestamp.now(),
            "source_url": url,
        })
    return quotes


# 여러 페이지 수집
all_quotes = []
for page in range(1, 6):
    all_quotes.extend(scrape_quotes(f"https://quotes.toscrape.com/page/{page}/"))

# DataFrame 변환
df = pd.DataFrame(all_quotes)
print(df.head())
print(df.dtypes)
