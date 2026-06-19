from playwright.sync_api import sync_playwright


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com/scroll")

    max_scrolls = 10
    for i in range(max_scrolls):
        prev_count = page.locator("div.quote").count()

        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

        try:
            # 개수가 늘어날 때까지 최대 5초 대기
            page.wait_for_function(
                f"document.querySelectorAll('div.quote').length > {prev_count}",
                timeout=5000,
            )
        except Exception:
            print(f"{i+1}번째 스크롤에서 새 항목 없음. 종료.")
            break

        print(f"스크롤 {i+1}: {page.locator('div.quote').count()}개")

    browser.close()
