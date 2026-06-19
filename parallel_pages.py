import asyncio
import httpx
from bs4 import BeautifulSoup


async def fetch_page(client, page_num):
    response = await client.get(f"https://quotes.toscrape.com/page/{page_num}/")
    soup = BeautifulSoup(response.text, "lxml")
    return [q.select_one("span.text").get_text(strip=True) for q in soup.select("div.quote")]


async def main():
    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(*[fetch_page(client, i) for i in range(1, 11)])
    all_quotes = [q for page in results for q in page]
    print(f"총 {len(all_quotes)}개")


asyncio.run(main())
