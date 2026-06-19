import asyncio
import time
import httpx
from bs4 import BeautifulSoup


async def scrape_one(client, url):
    response = await client.get(url, timeout=10)
    soup = BeautifulSoup(response.text, "lxml")
    return len(soup.select("div.quote"))


async def bench():
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]
    start = time.time()
    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(*[scrape_one(client, url) for url in urls])
    total = sum(results)
    elapsed = time.time() - start
    print(f"비동기(무제한): {len(urls)}페이지, {total}개 quote, {elapsed:.2f}초")


asyncio.run(bench())
