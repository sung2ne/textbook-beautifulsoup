import asyncio
from playwright.async_api import async_playwright


async def scrape_one(browser, url):
    page = await browser.new_page()
    try:
        await page.goto(url, wait_until="networkidle")
        title = await page.title()
        quote_count = await page.locator("div.quote").count()
        return {"url": url, "title": title, "quotes": quote_count}
    finally:
        await page.close()


async def main():
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 6)]
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        results = await asyncio.gather(*[scrape_one(browser, url) for url in urls])
        await browser.close()

    for r in results:
        print(r)


asyncio.run(main())
