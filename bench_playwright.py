import asyncio
import time
from playwright.async_api import async_playwright


async def scrape_one(browser, url):
    page = await browser.new_page()
    try:
        await page.goto(url, wait_until="networkidle")
        return await page.locator("div.quote").count()
    finally:
        await page.close()


async def bench():
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]
    start = time.time()
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        results = await asyncio.gather(*[scrape_one(browser, url) for url in urls])
        await browser.close()
    total = sum(results)
    elapsed = time.time() - start
    print(f"Playwright(10 페이지 동시): {len(urls)}페이지, {total}개, {elapsed:.2f}초")


asyncio.run(bench())
