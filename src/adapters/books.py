from typing import Iterator
from urllib.parse import urljoin
from bs4 import BeautifulSoup
from src.adapters.base import NewsAdapter


class BooksAdapter(NewsAdapter):
    SOURCE_NAME = "books-news"
    BASE_URL = "https://books.toscrape.com"

    def extract_headlines(self, html: str) -> Iterator[dict]:
        soup = BeautifulSoup(html, "lxml")
        for article in soup.select("article.product_pod"):
            link = article.select_one("h3 a")
            if not link:
                continue

            title = link.get("title") or link.get_text(strip=True)
            relative_url = link.get("href", "")
            full_url = urljoin(self.BASE_URL + "/", relative_url)

            price_el = article.select_one("p.price_color")
            availability_el = article.select_one("p.availability")

            summary_parts = []
            if price_el:
                summary_parts.append(price_el.get_text(strip=True))
            if availability_el:
                summary_parts.append(availability_el.get_text(strip=True))

            yield {
                "title": title,
                "url": full_url,
                "category": "books",
                "summary": " · ".join(summary_parts),
            }
