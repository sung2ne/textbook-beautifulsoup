from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com")

    # 페이지의 quote 개수를 JS로
    count = page.evaluate("document.querySelectorAll('div.quote').length")
    print(count)  # 10

    # 데이터 일괄 추출 (Python으로 dict 리스트 반환)
    quotes = page.evaluate("""
        () => Array.from(document.querySelectorAll('div.quote')).map(q => ({
            text: q.querySelector('span.text').textContent,
            author: q.querySelector('small.author').textContent,
        }))
    """)
    for q in quotes[:3]:
        print(q)

    # 스크롤 끝까지 내리기
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

    browser.close()
