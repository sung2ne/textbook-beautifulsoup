import asyncio
import httpx
from typing import AsyncIterator


async def fetch_html(client: httpx.AsyncClient, url: str) -> tuple[str, str] | None:
    try:
        response = await client.get(url, timeout=15)
        response.raise_for_status()
        return url, response.text
    except Exception as e:
        print(f"실패 {url}: {e}")
        return None


async def crawl_urls(urls: list[str], concurrency: int = 5):
    sem = asyncio.Semaphore(concurrency)
    limits = httpx.Limits(max_connections=concurrency)

    async def fetch_with_sem(client, url):
        async with sem:
            return await fetch_html(client, url)

    async with httpx.AsyncClient(limits=limits) as client:
        results = await asyncio.gather(*[fetch_with_sem(client, url) for url in urls])

    return [r for r in results if r]
