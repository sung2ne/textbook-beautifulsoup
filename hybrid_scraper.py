import asyncio
import httpx
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup


async def fetch_static(client, url):
    """정적 페이지는 httpx로 빠르게."""
    response = await client.get(url)
    return response.text


async def fetch_dynamic(browser, url):
    """동적 페이지는 Playwright."""
    page = await browser.new_page()
    try:
        await page.goto(url, wait_until="networkidle")
        return await page.content()
    finally:
        await page.close()


def needs_browser(html):
    """렌더링 후 데이터가 있는지 판단."""
    return "div.quote" not in html  # 단순 휴리스틱


async def scrape(url):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        async with httpx.AsyncClient() as client:
            # 일단 httpx로 시도
            html = await fetch_static(client, url)
            if needs_browser(html):
                print(f"  → Playwright 필요: {url}")
                html = await fetch_dynamic(browser, url)
        await browser.close()
    return html
