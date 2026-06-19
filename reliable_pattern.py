from playwright.sync_api import sync_playwright


def scrape_with_retry(url, max_retries=3):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for attempt in range(max_retries):
            try:
                page = browser.new_page()

                # 1. 페이지 이동 + networkidle 대기
                page.goto(url, wait_until="networkidle", timeout=30000)

                # 2. 핵심 요소가 나타날 때까지 대기
                page.wait_for_selector("div.quote", state="visible")

                # 3. 데이터 추출
                quotes = page.locator("div.quote").all()
                results = [q.locator("span.text").text_content() for q in quotes]

                page.close()
                browser.close()
                return results

            except Exception as e:
                print(f"시도 {attempt + 1} 실패: {e}")
                page.close()
        browser.close()
        return []


print(scrape_with_retry("https://quotes.toscrape.com"))
