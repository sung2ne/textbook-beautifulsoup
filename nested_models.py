from pydantic import BaseModel
from typing import Optional


class Author(BaseModel):
    name: str
    born: Optional[int] = None


class Quote(BaseModel):
    text: str
    author: Author
    tags: list[str] = []


# 중첩 dict도 자동 변환
data = {
    "text": "명언",
    "author": {"name": "Einstein", "born": 1879},
    "tags": ["wisdom"]
}
q = Quote(**data)
print(q.author.name)  # 'Einstein'
