def dedup_pipeline(headlines: list) -> list:
    """다단계 중복 제거."""
    # 1단계: URL 정규화 후 dedup
    for h in headlines:
        h.url = normalize_url(str(h.url))  # 가능하면 모델 단에서

    # 2단계: URL 동일 제거
    headlines = dedup_by_url(headlines)

    # 3단계: 정규화 제목 해시
    headlines = dedup_by_title(headlines)

    # 4단계 (선택): 유사도
    # headlines = dedup_by_similarity(headlines, threshold=92)

    return headlines
