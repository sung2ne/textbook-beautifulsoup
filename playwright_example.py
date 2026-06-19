from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com")

    # 자동 대기 — 명시적 대기 불필요
    for q in page.locator("div.quote").all():
        text = q.locator("span.text").text_content()
        author = q.locator("small.author").text_content()
        print(f"{author}: {text[:50]}")

    browser.close()
