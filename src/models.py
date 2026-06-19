from datetime import datetime
from pydantic import BaseModel, HttpUrl, Field
from typing import Optional


class CrawledPage(BaseModel):
    """원본 페이지."""
    url: HttpUrl
    title: str
    markdown: str  # 변환된 본문
    html: Optional[str] = None  # 원본 (디버깅용)
    fetched_at: datetime = Field(default_factory=datetime.utcnow)


class Chunk(BaseModel):
    """청크 단위 텍스트."""
    chunk_id: str  # url + 인덱스의 해시
    source_url: HttpUrl
    title: str
    text: str
    chunk_index: int
    total_chunks: int
    metadata: dict = Field(default_factory=dict)
    embedding: Optional[list[float]] = None
