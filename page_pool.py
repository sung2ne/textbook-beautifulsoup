from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup


def scrape_urls(urls: list[str]) -> list[dict]:
    """URL 리스트를 한 브라우저에서 순차 처리."""
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        for url in urls:
            page.goto(url, wait_until="networkidle")
            soup = BeautifulSoup(page.content(), "lxml")
            for q in soup.select("div.quote"):
                results.append({
                    "url": url,
                    "text": q.select_one("span.text").get_text(strip=True),
                })
        browser.close()
    return results


urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 4)]
quotes = scrape_urls(urls)
print(f"총 {len(quotes)}개 명언")
