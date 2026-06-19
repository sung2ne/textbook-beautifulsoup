from playwright.sync_api import sync_playwright


def login_and_save_state(login_url, username, password, state_path="state.json"):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # 디버깅 위해 보이게
        context = browser.new_context()
        page = context.new_page()

        page.goto(login_url)
        page.fill("input[name='username']", username)
        page.fill("input[name='password']", password)
        page.click("button[type='submit']")

        page.wait_for_url(lambda url: "/login" not in url)  # 로그인 페이지를 벗어남

        # 세션 상태 저장 (쿠키 + localStorage)
        context.storage_state(path=state_path)
        browser.close()


def use_saved_state(state_path="state.json"):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(storage_state=state_path)
        page = context.new_page()

        page.goto("https://example.com/profile")
        # 이미 로그인된 상태로 페이지 로드
        print(page.title())
        browser.close()


# 첫 실행 — 로그인하고 상태 저장
login_and_save_state("https://example.com/login", "alice", "secret")

# 다음 실행 — 로그인 없이 바로 사용
use_saved_state()
