from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://example.com/form")

    # 한 번에 여러 필드
    page.fill("input[name='name']", "홍길동")
    page.fill("input[name='email']", "hong@example.com")
    page.fill("textarea[name='message']", "안녕하세요")
    page.check("input[name='agree']")
    page.select_option("select[name='topic']", "general")

    # 제출
    page.click("button[type='submit']")

    # 결과 페이지 대기
    page.wait_for_selector(".thank-you")

    browser.close()
