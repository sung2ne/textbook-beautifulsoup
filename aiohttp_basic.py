import asyncio
import aiohttp


async def fetch(url):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            return await response.text()


async def main():
    html = await fetch("https://quotes.toscrape.com")
    print(html[:200])


asyncio.run(main())
