import logging
import time
from datetime import datetime
from pathlib import Path


class ResponsibleAcademicScraper:
    """학술 데이터 수집의 책임 있는 패턴."""

    def __init__(self, contact_email: str, purpose: str):
        self.contact_email = contact_email
        self.purpose = purpose
        self.user_agent = f"AcademicResearchBot/1.0 (mailto:{contact_email}; purpose: {purpose})"
        self.session_log = Path("scraping_log.jsonl")

    def log_request(self, url: str, status: int):
        """수집 이력 영구 기록."""
        import json
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "url": url,
            "status": status,
            "user_agent": self.user_agent,
            "purpose": self.purpose,
        }
        with self.session_log.open("a") as f:
            f.write(json.dumps(entry) + "\n")

    def can_collect(self, url: str) -> bool:
        """수집 가능 여부 검증."""
        # robots.txt 검사
        from urllib.robotparser import RobotFileParser
        from urllib.parse import urlparse
        parsed = urlparse(url)
        rp = RobotFileParser()
        rp.set_url(f"{parsed.scheme}://{parsed.netloc}/robots.txt")
        try:
            rp.read()
        except Exception:
            return True  # robots.txt 없음
        return rp.can_fetch(self.user_agent, url)


scraper = ResponsibleAcademicScraper(
    contact_email="researcher@university.ac.kr",
    purpose="LLM safety research, NIPS 2026 submission",
)
