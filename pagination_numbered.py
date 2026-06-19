from playwright.sync_api import sync_playwright
from urllib.parse import urljoin

BASE_URL = "https://quotes.toscrape.com"

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    all_quotes = []
    page_num = 1

    while True:
        url = f"{BASE_URL}/page/{page_num}/"
        page.goto(url, wait_until="networkidle")

        quotes = page.locator("div.quote").all()
        if not quotes:
            break

        for q in quotes:
            text = q.locator("span.text").text_content()
            author = q.locator("small.author").text_content()
            all_quotes.append({"text": text, "author": author})

        # "Next" 버튼이 있는지 확인
        next_btn = page.locator("li.next a")
        if not next_btn.is_visible():
            break

        page_num += 1

    print(f"총 {len(all_quotes)}개 명언")
    browser.close()
