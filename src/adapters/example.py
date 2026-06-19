from typing import Iterator
from bs4 import BeautifulSoup
from src.adapters.base import NewsAdapter


class ExampleNewsAdapter(NewsAdapter):
    SOURCE_NAME = "example-news"
    BASE_URL = "https://your-test-site.com/news"

    def extract_headlines(self, html: str) -> Iterator[dict]:
        soup = BeautifulSoup(html, "lxml")
        for article in soup.select("article.news-item"):
            yield {
                "title": article.select_one("h2").get_text(strip=True),
                "url": article.select_one("a")["href"],
                "summary": article.select_one("p.excerpt").get_text(strip=True),
            }
