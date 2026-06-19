from playwright.sync_api import sync_playwright
from playwright_stealth import stealth_sync


with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False,  # Cloudflare는 headless를 더 의심
        args=["--disable-blink-features=AutomationControlled"],
    )
    context = browser.new_context()
    page = context.new_page()
    stealth_sync(page)

    page.goto("https://cloudflare-protected-site.com")
    page.wait_for_timeout(10000)  # JS Challenge 통과 대기

    print(page.content()[:500])
    browser.close()
