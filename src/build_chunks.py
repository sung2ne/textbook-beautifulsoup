import hashlib
from src.models import Chunk


def build_chunks(page: dict, chunker_result: list[dict]) -> list[Chunk]:
    """페이지와 청크 결과를 합쳐 Chunk 객체로."""
    total = len(chunker_result)
    chunks = []

    for i, c in enumerate(chunker_result):
        chunk_id = hashlib.md5(f"{page['url']}#{i}".encode()).hexdigest()
        chunks.append(Chunk(
            chunk_id=chunk_id,
            source_url=page["url"],
            title=page.get("title", ""),
            text=c["text"],
            chunk_index=i,
            total_chunks=total,
            metadata={
                "h1": c.get("h1", ""),
                "h2": c.get("h2", ""),
                "h3": c.get("h3", ""),
                "author": page.get("author"),
                "published_at": page.get("published_at"),
            },
        ))
    return chunks
