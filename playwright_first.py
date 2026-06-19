from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # 창 보이게
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com")

    # 첫 명언 가져오기
    first_quote = page.locator("div.quote span.text").first.text_content()
    print(first_quote)

    browser.close()
