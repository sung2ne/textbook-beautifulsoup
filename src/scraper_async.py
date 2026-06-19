import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
from src.scraper import _parse_product
from src.models import ProductSnapshot


async def scrape_one_async(browser, url) -> ProductSnapshot | None:
    page = await browser.new_page()
    try:
        await page.goto(url, wait_until="networkidle", timeout=30000)
        await page.wait_for_selector("p.price_color", timeout=10000)
        html = await page.content()
        soup = BeautifulSoup(html, "lxml")
        return _parse_product(soup, url)
    except Exception:
        return None
    finally:
        await page.close()


async def scrape_many_async(urls: list[str], concurrency: int = 3) -> list[ProductSnapshot]:
    sem = asyncio.Semaphore(concurrency)
    async with async_playwright() as p:
        browser = await p.chromium.launch()

        async def fetch(url):
            async with sem:
                return await scrape_one_async(browser, url)

        results = await asyncio.gather(*[fetch(url) for url in urls])
        await browser.close()
    return [s for s in results if s]


# 사용
urls = [...]
snapshots = asyncio.run(scrape_many_async(urls, concurrency=3))
