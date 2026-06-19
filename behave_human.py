from playwright.sync_api import sync_playwright
import random
import time


def human_like_navigation(page):
    """사람처럼 페이지를 둘러보기."""
    # 마우스 무작위 이동
    for _ in range(3):
        x = random.randint(100, 800)
        y = random.randint(100, 600)
        page.mouse.move(x, y, steps=random.randint(5, 15))
        time.sleep(random.uniform(0.5, 1.5))

    # 약간 스크롤
    page.evaluate(f"window.scrollBy(0, {random.randint(100, 500)})")
    time.sleep(random.uniform(1, 2))


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://example.com")
    human_like_navigation(page)
    # 이후 작업
    browser.close()
