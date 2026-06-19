from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch()
page = browser.new_page()
page.goto("https://quotes.toscrape.com")
print(page.title())
browser.close()
playwright.stop()
