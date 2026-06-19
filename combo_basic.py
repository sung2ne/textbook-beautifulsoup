from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com", wait_until="networkidle")

    # 렌더링 완료 후 HTML 가져오기
    html = page.content()
    browser.close()

# BS4로 파싱
soup = BeautifulSoup(html, "lxml")
for q in soup.select("div.quote"):
    text = q.select_one("span.text").get_text(strip=True)
    author = q.select_one("small.author").get_text(strip=True)
    print(f"{author}: {text[:50]}")
