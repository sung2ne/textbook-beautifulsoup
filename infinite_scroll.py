from playwright.sync_api import sync_playwright


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com/scroll", wait_until="networkidle")

    # 현재 quote 개수
    prev_count = page.locator("div.quote").count()
    print(f"초기: {prev_count}개")

    while True:
        # 끝까지 스크롤
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

        # 새 콘텐츠 로드 대기
        page.wait_for_timeout(1500)

        # 새 개수
        current_count = page.locator("div.quote").count()
        if current_count == prev_count:
            print(f"더 이상 추가 없음. 총 {current_count}개")
            break

        prev_count = current_count
        print(f"현재: {current_count}개")

    browser.close()
