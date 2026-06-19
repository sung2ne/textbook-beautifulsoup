from playwright.sync_api import sync_playwright


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://example.com/products")

    while True:
        load_more = page.locator("button.load-more")
        if not load_more.is_visible():
            print("더보기 버튼 없음 — 모두 로드됨")
            break

        prev_count = page.locator(".product").count()
        load_more.click()

        # 새 항목이 추가되기를 기다림
        try:
            page.wait_for_function(
                f"document.querySelectorAll('.product').length > {prev_count}",
                timeout=5000,
            )
        except Exception:
            print("새 항목 로드 실패")
            break

    products = page.locator(".product").all()
    print(f"총 {len(products)}개 상품")
    browser.close()
