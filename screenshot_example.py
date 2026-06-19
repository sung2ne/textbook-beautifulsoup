from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com")

    # 전체 페이지 (보이는 영역만)
    page.screenshot(path="screenshot.png")

    # 전체 스크롤 영역
    page.screenshot(path="full.png", full_page=True)

    # 특정 요소만
    quote = page.locator("div.quote").first
    quote.screenshot(path="quote.png")

    # 클립 (좌표 지정)
    page.screenshot(path="clip.png", clip={"x": 0, "y": 0, "width": 800, "height": 600})

    browser.close()
