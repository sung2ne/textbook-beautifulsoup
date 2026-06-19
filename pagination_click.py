from playwright.sync_api import sync_playwright


def scrape_current_page(page):
    return [q.text_content() for q in page.locator(".item").all()]


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://example.com/list")

    all_items = []
    while True:
        items = scrape_current_page(page)
        all_items.extend(items)
        print(f"누적 {len(all_items)}개")

        next_btn = page.locator("button.next")
        if not next_btn.is_enabled():
            break

        # 클릭 후 첫 항목이 바뀌기를 기다림
        first_item_before = page.locator(".item").first.text_content()
        next_btn.click()
        page.wait_for_function(
            f"document.querySelector('.item')?.textContent !== {first_item_before!r}",
            timeout=10000,
        )

    browser.close()
