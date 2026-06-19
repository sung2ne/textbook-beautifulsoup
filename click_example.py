from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com")

    # Login 링크 클릭
    page.click("a[href='/login']")

    # URL이 바뀐 것 확인
    page.wait_for_url("**/login")
    print(page.url)

    browser.close()
