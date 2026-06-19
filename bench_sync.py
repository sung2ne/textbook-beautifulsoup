import time
import requests
from bs4 import BeautifulSoup


def scrape_one(url):
    response = requests.get(url, timeout=10)
    soup = BeautifulSoup(response.text, "lxml")
    return len(soup.select("div.quote"))


def bench():
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]
    start = time.time()
    total = sum(scrape_one(url) for url in urls)
    elapsed = time.time() - start
    print(f"동기 직렬: {len(urls)}페이지, {total}개 quote, {elapsed:.2f}초")


bench()
