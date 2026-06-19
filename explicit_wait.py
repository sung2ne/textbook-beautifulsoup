from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com")

    # quote 영역이 나타날 때까지 (이미 있을 거지만)
    page.wait_for_selector("div.quote", timeout=10000)  # 10초

    # 보이기까지 기다리기
    page.wait_for_selector("div.quote", state="visible")

    # 사라지기까지 기다리기 (스피너 사라짐 등)
    # page.wait_for_selector("#loading", state="hidden")

    browser.close()
