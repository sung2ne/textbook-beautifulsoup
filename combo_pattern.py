from playwright.sync_api import sync_playwright, Page
from bs4 import BeautifulSoup
from typing import Iterator


def render_page(url: str, wait_selector: str | None = None) -> str:
    """Playwright로 페이지 렌더링하고 HTML 반환."""
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url, wait_until="networkidle")
        if wait_selector:
            page.wait_for_selector(wait_selector)
        html = page.content()
        browser.close()
    return html


def parse_quotes(html: str) -> Iterator[dict]:
    """HTML에서 명언 추출."""
    soup = BeautifulSoup(html, "lxml")
    for q in soup.select("div.quote"):
        yield {
            "text": q.select_one("span.text").get_text(strip=True),
            "author": q.select_one("small.author").get_text(strip=True),
            "tags": [t.get_text() for t in q.select("a.tag")],
        }


if __name__ == "__main__":
    html = render_page("https://quotes.toscrape.com", wait_selector="div.quote")
    for quote in parse_quotes(html):
        print(quote)
