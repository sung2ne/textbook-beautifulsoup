from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    # 페이지 이동
    page.goto("https://quotes.toscrape.com")

    # 제목·URL
    print(page.title())
    print(page.url)

    # 페이지의 HTML 전체 가져오기 (BS4에 넘길 때)
    html = page.content()
    print(len(html))

    # JavaScript 실행
    user_agent = page.evaluate("navigator.userAgent")
    print(user_agent)

    # 새로고침
    page.reload()

    # 뒤로·앞으로
    # page.go_back()
    # page.go_forward()

    browser.close()
