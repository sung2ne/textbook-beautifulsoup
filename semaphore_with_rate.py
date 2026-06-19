import asyncio
import time
import httpx


class AsyncRateLimiter:
    """초당 N회로 요청 빈도 제한."""
    def __init__(self, calls_per_second: float):
        self.delay = 1.0 / calls_per_second
        self.last_call = 0.0
        self.lock = asyncio.Lock()

    async def acquire(self):
        async with self.lock:
            now = time.time()
            wait = max(0, self.last_call + self.delay - now)
            if wait > 0:
                await asyncio.sleep(wait)
            self.last_call = time.time()


async def fetch(client, url, rate_limiter):
    await rate_limiter.acquire()
    response = await client.get(url)
    return response.text


async def main():
    rate_limiter = AsyncRateLimiter(calls_per_second=2)  # 초당 2회
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]

    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(
            *[fetch(client, url, rate_limiter) for url in urls]
        )

    print(f"{len(results)}개 완료")


asyncio.run(main())
