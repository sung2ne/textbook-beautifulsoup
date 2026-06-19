from pydantic import BaseModel, Field, HttpUrl, field_validator, ValidationError
from typing import Optional
from datetime import datetime


class ScrapedArticle(BaseModel):
    title: str = Field(min_length=1, max_length=500)
    body: str = Field(min_length=10)
    author: Optional[str] = None
    url: HttpUrl
    published_at: Optional[datetime] = None
    scraped_at: datetime = Field(default_factory=datetime.utcnow)

    @field_validator("title", "body")
    @classmethod
    def normalize_whitespace(cls, v):
        import re
        return re.sub(r"\s+", " ", v).strip()


# 사용
raw = {
    "title": "  뉴스 제목  ",
    "body": "긴 본문이 들어옴...",
    "url": "https://example.com/article/123",
}

try:
    article = ScrapedArticle(**raw)
    print(article.title)  # 공백 정제됨
except ValidationError as e:
    print(f"검증 실패: {e.errors()}")
