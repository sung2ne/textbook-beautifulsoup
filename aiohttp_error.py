import asyncio
import aiohttp


async def safe_fetch(session, url):
    try:
        async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
            response.raise_for_status()
            return await response.text()
    except aiohttp.ClientError as e:
        print(f"클라이언트 에러: {e}")
    except asyncio.TimeoutError:
        print(f"타임아웃: {url}")
    return None


async def main():
    urls = ["https://httpbin.org/status/200", "https://httpbin.org/status/500"]
    async with aiohttp.ClientSession() as session:
        for url in urls:
            result = await safe_fetch(session, url)
            print(url, "→", "OK" if result else "FAIL")


asyncio.run(main())
