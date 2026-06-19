from typing import Iterator
from bs4 import BeautifulSoup
from src.adapters.base import NewsAdapter


class QuotesAdapter(NewsAdapter):
    SOURCE_NAME = "quotes-news"
    BASE_URL = "https://quotes.toscrape.com"

    def extract_headlines(self, html: str) -> Iterator[dict]:
        soup = BeautifulSoup(html, "lxml")
        for quote in soup.select("div.quote"):
            text_el = quote.select_one("span.text")
            author_el = quote.select_one("small.author")
            if not text_el or not author_el:
                continue

            title = text_el.get_text(strip=True)
            author = author_el.get_text(strip=True)

            yield {
                "title": title[:200],
                "url": f"{self.BASE_URL}/author/{author.replace(' ', '-')}",
                "category": "wisdom",
                "summary": f"by {author}",
            }
