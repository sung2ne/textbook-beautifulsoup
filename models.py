from datetime import datetime
from pydantic import BaseModel, HttpUrl, Field
from typing import Optional


class Headline(BaseModel):
    """수집된 뉴스 헤드라인 한 건."""
    source: str = Field(min_length=1, max_length=50)
    title: str = Field(min_length=5, max_length=500)
    url: HttpUrl
    published_at: Optional[datetime] = None
    scraped_at: datetime = Field(default_factory=datetime.utcnow)

    # 분류·검색을 위한 부가 정보
    category: Optional[str] = None
    summary: Optional[str] = Field(default=None, max_length=2000)
