import asyncio
from urllib.parse import urlparse
from collections import defaultdict


class PerDomainSemaphore:
    def __init__(self, per_domain_concurrency=3):
        self.per_domain_concurrency = per_domain_concurrency
        self.semaphores: dict[str, asyncio.Semaphore] = defaultdict(
            lambda: asyncio.Semaphore(per_domain_concurrency)
        )

    def get(self, url):
        domain = urlparse(url).netloc
        return self.semaphores[domain]


async def fetch(client, url, sem_pool):
    sem = sem_pool.get(url)
    async with sem:
        response = await client.get(url)
        return response.text


async def main():
    sem_pool = PerDomainSemaphore(per_domain_concurrency=3)
    urls = [...]  # 여러 도메인 섞임
    async with httpx.AsyncClient() as client:
        await asyncio.gather(*[fetch(client, url, sem_pool) for url in urls])
