from bs4 import BeautifulSoup


def extract_main_content(html: str) -> str | None:
    """페이지에서 메인 본문 영역만 추출."""
    soup = BeautifulSoup(html, "lxml")

    # 자주 사용되는 본문 컨테이너 후보
    candidates = [
        "main",
        "article",
        '[role="main"]',
        ".main-content",
        ".content",
        "#content",
    ]

    for selector in candidates:
        el = soup.select_one(selector)
        if el:
            return str(el)

    # 폴백 — body 전체
    body = soup.find("body")
    return str(body) if body else None


def html_to_markdown(html: str) -> str:
    main = extract_main_content(html)
    if not main:
        return ""

    # 광고·푸터·navigation 같은 불필요 요소 제거
    soup = BeautifulSoup(main, "lxml")
    for selector in ["nav", "footer", "aside", ".ads", ".advertisement", ".sidebar"]:
        for el in soup.select(selector):
            el.decompose()

    return html_to_markdown_basic(str(soup))
