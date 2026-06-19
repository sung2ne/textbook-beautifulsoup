import asyncio
import aiohttp
from bs4 import BeautifulSoup


async def fetch_and_parse(session, url):
    try:
        async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
            html = await response.text()
            soup = BeautifulSoup(html, "lxml")
            return [{
                "url": url,
                "text": q.select_one("span.text").get_text(strip=True),
                "author": q.select_one("small.author").get_text(strip=True),
            } for q in soup.select("div.quote")]
    except Exception as e:
        print(f"실패 {url}: {e}")
        return []


async def scrape_all(urls):
    connector = aiohttp.TCPConnector(limit=10)
    async with aiohttp.ClientSession(connector=connector) as session:
        results = await asyncio.gather(*[fetch_and_parse(session, url) for url in urls])
    return [item for page_results in results for item in page_results]


async def main():
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]
    quotes = await scrape_all(urls)
    print(f"총 {len(quotes)}개")


asyncio.run(main())
