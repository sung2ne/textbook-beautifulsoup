from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com")

    # CSS Selector
    quotes = page.locator("div.quote")
    print(f"명언 {quotes.count()}개")

    # 첫 매칭
    first = quotes.first
    print(first.text_content())

    # n번째
    print(quotes.nth(1).text_content())

    # 텍스트로 찾기
    einstein = page.get_by_text("Albert Einstein").first
    print(einstein.text_content())

    # role로 찾기 (접근성 기반)
    page.get_by_role("link", name="Login")  # Login 링크

    browser.close()
