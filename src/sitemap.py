import requests
from bs4 import BeautifulSoup
from typing import Iterator


def fetch_sitemap_urls(sitemap_url: str) -> Iterator[dict]:
    """sitemap.xml에서 URL과 메타데이터 추출."""
    response = requests.get(sitemap_url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "xml")

    # 1. sitemap_index인 경우 — 자식 sitemap 재귀 처리
    sitemaps = soup.find_all("sitemap")
    if sitemaps:
        for sm in sitemaps:
            loc = sm.find("loc")
            if loc:
                yield from fetch_sitemap_urls(loc.get_text(strip=True))
        return

    # 2. 일반 sitemap — url 목록
    for url_el in soup.find_all("url"):
        loc = url_el.find("loc")
        if not loc:
            continue
        lastmod = url_el.find("lastmod")
        priority = url_el.find("priority")
        yield {
            "url": loc.get_text(strip=True),
            "lastmod": lastmod.get_text(strip=True) if lastmod else None,
            "priority": float(priority.get_text()) if priority else None,
        }


# 사용
for item in fetch_sitemap_urls("https://example.com/sitemap.xml"):
    print(item["url"])
