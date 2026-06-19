import asyncio
import httpx
from bs4 import BeautifulSoup


async def fetch_and_parse(client, url):
    try:
        response = await client.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "lxml")
        return [{
            "url": url,
            "text": q.select_one("span.text").get_text(strip=True),
            "author": q.select_one("small.author").get_text(strip=True),
        } for q in soup.select("div.quote")]
    except Exception as e:
        print(f"실패 {url}: {e}")
        return []


async def scrape_all(urls):
    limits = httpx.Limits(max_connections=10)
    async with httpx.AsyncClient(limits=limits) as client:
        results = await asyncio.gather(*[fetch_and_parse(client, url) for url in urls])
    return [item for r in results for item in r]


async def main():
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]
    quotes = await scrape_all(urls)
    print(f"총 {len(quotes)}개")


asyncio.run(main())
