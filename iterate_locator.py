from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com")

    quotes = page.locator("div.quote").all()  # 리스트로 변환
    for quote in quotes[:3]:
        text = quote.locator("span.text").text_content()
        author = quote.locator("small.author").text_content()
        print(f"{author}: {text[:50]}")

    browser.close()
