from bs4 import BeautifulSoup
from dataclasses import dataclass


@dataclass
class Article:
    title: str
    body: str
    author: str | None = None


class SiteAdapter:
    """사이트별 추출 로직을 분리."""
    SELECTORS = {}  # 자식 클래스에서 정의

    def extract(self, soup: BeautifulSoup) -> Article:
        return Article(
            title=self._select(soup, "title"),
            body=self._select(soup, "body"),
            author=self._select(soup, "author"),
        )

    def _select(self, soup, key):
        for selector in self.SELECTORS.get(key, []):
            el = soup.select_one(selector)
            if el:
                return el.get_text(strip=True)
        return None


class SiteA(SiteAdapter):
    SELECTORS = {
        "title": ["h1.headline", "h1"],
        "body": ["div.article-body", "article"],
        "author": ["span.byline", ".author"],
    }


class SiteB(SiteAdapter):
    SELECTORS = {
        "title": ["h1[itemprop='headline']", "h1"],
        "body": ["[itemprop='articleBody']", "article"],
        "author": ["[itemprop='author']", ".meta-author"],
    }


# 사용
adapters = {"site-a.com": SiteA(), "site-b.com": SiteB()}

def parse_article(url, html):
    domain = url.split("/")[2]
    soup = BeautifulSoup(html, "lxml")
    return adapters[domain].extract(soup)
