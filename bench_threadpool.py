import time
from concurrent.futures import ThreadPoolExecutor
import requests
from bs4 import BeautifulSoup


def scrape_one(url):
    response = requests.get(url, timeout=10)
    soup = BeautifulSoup(response.text, "lxml")
    return len(soup.select("div.quote"))


def bench():
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]
    start = time.time()
    with ThreadPoolExecutor(max_workers=10) as executor:
        results = list(executor.map(scrape_one, urls))
    total = sum(results)
    elapsed = time.time() - start
    print(f"스레드풀(10): {len(urls)}페이지, {total}개 quote, {elapsed:.2f}초")


bench()
