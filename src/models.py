from datetime import date
from pydantic import BaseModel, Field, HttpUrl
from typing import Optional


class Author(BaseModel):
    name: str
    affiliation: Optional[str] = None
    orcid: Optional[str] = None
    semantic_scholar_id: Optional[str] = None


class Paper(BaseModel):
    title: str
    abstract: Optional[str] = None
    authors: list[Author] = []
    doi: Optional[str] = None
    arxiv_id: Optional[str] = None
    published_date: Optional[date] = None
    venue: Optional[str] = None  # 저널·학회 이름
    pdf_url: Optional[HttpUrl] = None
    citations_count: Optional[int] = None
    references: list[str] = []  # DOI 리스트
    keywords: list[str] = []
