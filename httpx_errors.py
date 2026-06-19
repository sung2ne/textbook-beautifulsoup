import asyncio
import httpx


async def safe_fetch(client, url):
    try:
        response = await client.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except httpx.HTTPStatusError as e:
        print(f"HTTP {e.response.status_code}: {url}")
    except httpx.RequestError as e:
        print(f"요청 에러: {e}")
    return None


async def main():
    async with httpx.AsyncClient() as client:
        urls = ["https://httpbin.org/status/200", "https://httpbin.org/status/500"]
        for url in urls:
            result = await safe_fetch(client, url)
            print(url, "→", "OK" if result else "FAIL")


asyncio.run(main())
