from abc import ABC, abstractmethod
from typing import Iterator
import logging
import requests
from bs4 import BeautifulSoup
from tenacity import retry, stop_after_attempt, wait_random_exponential

from src.models import Headline

logger = logging.getLogger(__name__)


class NewsAdapter(ABC):
    SOURCE_NAME: str = "unknown"
    BASE_URL: str = ""

    DEFAULT_HEADERS = {
        "User-Agent": "MyNewsBot/1.0 (research; contact@example.com)",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9",
        "Accept-Language": "ko-KR,ko;q=0.9,en;q=0.8",
    }

    @retry(stop=stop_after_attempt(3), wait=wait_random_exponential(multiplier=2, max=30))
    def fetch_html(self, url: str) -> str:
        response = requests.get(url, headers=self.DEFAULT_HEADERS, timeout=10)
        response.raise_for_status()
        return response.text

    @abstractmethod
    def extract_headlines(self, html: str) -> Iterator[dict]:
        ...

    def scrape(self) -> list[Headline]:
        results = []
        try:
            html = self.fetch_html(self.BASE_URL)
        except Exception as e:
            logger.error(f"[{self.SOURCE_NAME}] fetch 실패: {e}")
            return results

        for raw in self.extract_headlines(html):
            try:
                headline = Headline(source=self.SOURCE_NAME, **raw)
                results.append(headline)
            except Exception as e:
                logger.warning(f"[{self.SOURCE_NAME}] 검증 실패 {raw}: {e}")

        logger.info(f"[{self.SOURCE_NAME}] {len(results)}건 수집")
        return results
