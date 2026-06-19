import asyncio
import aiohttp


async def fetch_one(session, url):
    async with session.get(url) as response:
        return await response.text()


async def main():
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]

    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(*[fetch_one(session, url) for url in urls])

    for url, html in zip(urls, results):
        print(f"{url}: {len(html)}자")


asyncio.run(main())
