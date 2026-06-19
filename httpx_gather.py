import asyncio
import httpx


async def fetch(client, url):
    response = await client.get(url, timeout=10)
    return response.text


async def main():
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]
    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(*[fetch(client, url) for url in urls])
    print(f"{len(results)}개 페이지 수집")


asyncio.run(main())
