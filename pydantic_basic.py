from pydantic import BaseModel


class Quote(BaseModel):
    text: str
    author: str
    tags: list[str] = []


# 검증 — 정상 데이터
q = Quote(text="명언 1", author="작가 A", tags=["love", "courage"])
print(q)

# 검증 실패
try:
    Quote(text="명언 2")  # author 누락
except ValueError as e:
    print(f"검증 실패: {e}")
