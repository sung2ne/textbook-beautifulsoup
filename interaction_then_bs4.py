from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    # 검색 폼 입력
    page.goto("https://example.com/search")
    page.fill("input[name='q']", "BeautifulSoup")
    page.click("button[type='submit']")

    # 결과 페이지 로드 대기
    page.wait_for_selector(".result-item")

    # 결과 HTML 추출
    html = page.content()
    browser.close()

# BS4로 결과 파싱
soup = BeautifulSoup(html, "lxml")
for item in soup.select(".result-item"):
    title = item.select_one("h3").get_text(strip=True)
    url = item.select_one("a")["href"]
    print(f"{title}: {url}")
