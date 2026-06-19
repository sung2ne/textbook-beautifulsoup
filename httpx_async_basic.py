import asyncio
import httpx


async def fetch(client, url):
    response = await client.get(url)
    return response.text


async def main():
    async with httpx.AsyncClient() as client:
        urls = [
            "https://quotes.toscrape.com/page/1/",
            "https://quotes.toscrape.com/page/2/",
            "https://quotes.toscrape.com/page/3/",
        ]
        # gather로 동시 실행
        results = await asyncio.gather(*[fetch(client, url) for url in urls])
        for url, html in zip(urls, results):
            print(f"{url}: {len(html)}자")


asyncio.run(main())
