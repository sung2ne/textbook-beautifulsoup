from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base
from pydantic import BaseModel

Base = declarative_base()


class QuoteDB(Base):
    __tablename__ = "quotes"
    id = Column(Integer, primary_key=True)
    text = Column(Text)
    author = Column(String(100))


class QuoteInput(BaseModel):
    text: str
    author: str


# 검증 후 저장
raw = {"text": "명언", "author": "작가"}
validated = QuoteInput(**raw)
db_quote = QuoteDB(**validated.model_dump())
session.add(db_quote)
session.commit()
