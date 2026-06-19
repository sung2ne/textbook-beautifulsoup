from bs4 import BeautifulSoup


def find_first(soup, selectors: list, get_text: bool = True):
    """selector 리스트를 순서대로 시도, 첫 매칭 반환."""
    for selector in selectors:
        el = soup.select_one(selector)
        if el:
            return el.get_text(strip=True) if get_text else el
    return None


# 사용
html = """
<article>
    <p class="intro">소개 본문입니다.</p>
</article>
"""

soup = BeautifulSoup(html, "lxml")

intro = find_first(soup, [
    "article p.intro",          # 1순위 (현재 구조)
    "article .lead",             # 2순위 (구 디자인)
    "article > p:first-of-type", # 3순위 (마지막 보루)
])

print(intro)
