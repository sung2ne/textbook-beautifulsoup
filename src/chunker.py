def chunk_smart(md: str, max_chars: int = 800, overlap: int = 100) -> list[dict]:
    """헤더 단위로 큰 청크 만들고, 너무 크면 다시 자르기."""
    sections = chunk_by_markdown_headers(md)
    final_chunks = []

    for section in sections:
        text = section["text"]
        if len(text) <= max_chars:
            final_chunks.append({**section, "text": text})
        else:
            # 헤더가 크면 문장 단위로 다시 자르기
            sub_chunks = chunk_by_sentences(text, max_chars=max_chars, overlap_sentences=1)
            for sub in sub_chunks:
                final_chunks.append({**section, "text": sub})

    return final_chunks
