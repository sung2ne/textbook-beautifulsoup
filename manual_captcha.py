from playwright.sync_api import sync_playwright


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # 사람이 볼 수 있게
    page = browser.new_page()
    page.goto("https://example.com/login")

    # 폼 자동 입력
    page.fill("input[name='username']", "alice")
    page.fill("input[name='password']", "secret")

    # CAPTCHA는 사람이 직접
    input("CAPTCHA를 풀고 Enter를 누르세요...")

    # 자동 제출
    page.click("button[type='submit']")
    page.wait_for_url(lambda url: "/login" not in url)

    # 이후는 자동
    page.context.storage_state(path="state.json")
    browser.close()
