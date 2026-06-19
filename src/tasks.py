import logging
import requests
from bs4 import BeautifulSoup
from src.celery_app import app


logger = logging.getLogger(__name__)


@app.task(bind=True, max_retries=3)
def scrape_page(self, url: str) -> dict:
    """단일 페이지 스크래핑 작업."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, "lxml")
        quotes = []
        for q in soup.select("div.quote"):
            quotes.append({
                "text": q.select_one("span.text").get_text(strip=True),
                "author": q.select_one("small.author").get_text(strip=True),
            })

        return {
            "url": url,
            "quotes": quotes,
            "count": len(quotes),
        }
    except requests.RequestException as exc:
        logger.warning(f"Retry {url}: {exc}")
        raise self.retry(exc=exc, countdown=2 ** self.request.retries)
