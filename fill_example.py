from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com/login")

    # 필드에 값 입력
    page.fill("input[name='username']", "admin")
    page.fill("input[name='password']", "admin")

    # 폼 제출
    page.click("input[type='submit']")
    page.wait_for_load_state()

    print("로그인 후 URL:", page.url)

    browser.close()
