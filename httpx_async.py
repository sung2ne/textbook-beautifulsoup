import asyncio
import httpx


async def main():
    async with httpx.AsyncClient() as client:
        response = await client.get("https://quotes.toscrape.com")
        print(response.status_code)
        print(response.text[:200])


asyncio.run(main())
