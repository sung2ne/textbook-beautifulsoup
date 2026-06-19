from playwright.sync_api import sync_playwright
from playwright_stealth import stealth_sync


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    stealth_sync(page)  # 봇 특성 숨김
    page.goto("https://target-site.com")
    # ... 작업 ...
    browser.close()
