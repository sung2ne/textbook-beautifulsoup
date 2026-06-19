import asyncio
import time
import httpx

URLS = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]


def sync_fetch_all():
    start = time.time()
    with httpx.Client() as client:
        for url in URLS:
            client.get(url)
    return time.time() - start


async def async_fetch_all():
    start = time.time()
    async with httpx.AsyncClient() as client:
        await asyncio.gather(*[client.get(url) for url in URLS])
    return time.time() - start


print(f"동기 10개:  {sync_fetch_all():.2f}초")
print(f"비동기 10개: {asyncio.run(async_fetch_all()):.2f}초")
