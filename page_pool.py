import asyncio
from playwright.async_api import async_playwright


class PagePool:
    def __init__(self, browser, size: int):
        self.browser = browser
        self.size = size
        self.queue = asyncio.Queue()

    async def setup(self):
        for _ in range(self.size):
            page = await self.browser.new_page()
            await self.queue.put(page)

    async def acquire(self):
        return await self.queue.get()

    async def release(self, page):
        await self.queue.put(page)

    async def close(self):
        while not self.queue.empty():
            page = await self.queue.get()
            await page.close()


async def scrape_with_pool(pool, url):
    page = await pool.acquire()
    try:
        await page.goto(url, wait_until="networkidle")
        return await page.locator("div.quote").count()
    finally:
        await pool.release(page)


async def main():
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        pool = PagePool(browser, size=3)  # 동시 3개 페이지
        await pool.setup()

        results = await asyncio.gather(*[scrape_with_pool(pool, url) for url in urls])
        print(results)

        await pool.close()
        await browser.close()


asyncio.run(main())
