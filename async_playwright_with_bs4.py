import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup


async def render_and_parse(browser, url):
    page = await browser.new_page()
    try:
        await page.goto(url, wait_until="networkidle")
        await page.wait_for_selector("div.quote")
        html = await page.content()

        # BS4는 동기 — 빠르므로 그냥 호출
        soup = BeautifulSoup(html, "lxml")
        return [{
            "url": url,
            "text": q.select_one("span.text").get_text(strip=True),
            "author": q.select_one("small.author").get_text(strip=True),
        } for q in soup.select("div.quote")]
    finally:
        await page.close()


async def main():
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 6)]

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        results = await asyncio.gather(*[render_and_parse(browser, url) for url in urls])
        await browser.close()

    all_quotes = [q for r in results for q in r]
    print(f"총 {len(all_quotes)}개")


asyncio.run(main())
