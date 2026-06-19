from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com")

    # 첫 quote의 innerHTML
    first_quote_html = page.locator("div.quote").first.inner_html()

    # 첫 quote의 outerHTML (자기 자신 포함)
    first_quote_outer = page.locator("div.quote").first.evaluate("el => el.outerHTML")

    browser.close()

# 부분 HTML도 BS4가 처리
soup = BeautifulSoup(first_quote_outer, "lxml")
print(soup.prettify())
