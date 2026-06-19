from bs4 import BeautifulSoup


def debug_select(soup, selector: str, max_show: int = 3):
    """selector의 매칭 개수와 처음 몇 개를 출력."""
    results = soup.select(selector)
    print(f"[{selector}] → {len(results)}개 매칭")
    for i, r in enumerate(results[:max_show]):
        print(f"  {i+1}. {repr(r)[:100]}")
    if len(results) > max_show:
        print(f"  ... 그리고 {len(results) - max_show}개 더")
    print()


def debug_text(soup, selector: str):
    """매칭된 요소들의 텍스트만 출력."""
    for el in soup.select(selector):
        print(repr(el.get_text(strip=True)[:80]))
    print()


# 사용 예
import requests
response = requests.get("https://quotes.toscrape.com")
soup = BeautifulSoup(response.content, "lxml")

debug_select(soup, "div.quote")
debug_select(soup, "div.quote span.text")
debug_text(soup, "div.quote .author")
