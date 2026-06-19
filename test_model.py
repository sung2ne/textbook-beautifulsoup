from src.models import Headline


# 정상 데이터
h1 = Headline(
    source="quotes-news",
    title="이것은 첫 헤드라인입니다",
    url="https://example.com/articles/1",
    category="technology",
)
print(h1.model_dump_json(indent=2))

# 검증 실패 — title 너무 짧음
try:
    Headline(
        source="x",
        title="짧음",  # 5자 미만
        url="https://example.com",
    )
except Exception as e:
    print(f"실패: {e}")
