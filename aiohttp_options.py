import asyncio
import aiohttp


async def main():
    async with aiohttp.ClientSession(
        headers={"User-Agent": "Mozilla/5.0 ..."}
    ) as session:
        # GET + params
        async with session.get(
            "https://httpbin.org/get",
            params={"q": "BeautifulSoup", "page": 1},
        ) as response:
            print((await response.json())["args"])

        # POST + JSON
        async with session.post(
            "https://httpbin.org/post",
            json={"title": "안녕"},
        ) as response:
            print((await response.json())["json"])


asyncio.run(main())
