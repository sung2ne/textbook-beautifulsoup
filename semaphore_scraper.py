import asyncio
import httpx
from bs4 import BeautifulSoup


async def fetch_with_semaphore(semaphore, client, url):
    async with semaphore:
        response = await client.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "lxml")
        return [q.select_one("span.text").get_text(strip=True)
                for q in soup.select("div.quote")]


async def scrape_all(urls, concurrency=5):
    semaphore = asyncio.Semaphore(concurrency)
    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(
            *[fetch_with_semaphore(semaphore, client, url) for url in urls]
        )
    return [q for r in results for q in r]


async def main():
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]
    quotes = await scrape_all(urls, concurrency=3)
    print(f"총 {len(quotes)}개")


asyncio.run(main())
