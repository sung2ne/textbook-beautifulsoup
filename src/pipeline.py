from src.url_discovery import discover_all_urls
from src.html_to_md import html_to_markdown
from src.extract_with_meta import extract_page
from src.chunker import chunk_smart
from src.build_chunks import build_chunks
from src.embed import Embedder
from src.vectordb.chroma import ChromaStore


def run_full_pipeline(base_url: str):
    # 1. URL 발견
    urls = discover_all_urls(base_url)
    print(f"발견된 URL: {len(urls)}개")

    # 2. 페이지 다운로드 + 추출
    pages = []
    for url in urls:
        try:
            page = extract_page(url)
            pages.append(page)
        except Exception as e:
            print(f"실패 {url}: {e}")

    print(f"수집된 페이지: {len(pages)}개")

    # 3. 청킹
    all_chunks = []
    for page in pages:
        chunker_result = chunk_smart(page["markdown"])
        chunks = build_chunks(page, chunker_result)
        all_chunks.extend(chunks)

    print(f"총 청크: {len(all_chunks)}개")

    # 4. 임베딩
    embedder = Embedder()
    all_chunks = embedder.embed_chunks(all_chunks)

    # 5. 벡터 DB 적재
    store = ChromaStore()
    store.add_chunks(all_chunks)

    print(f"DB 누적: {store.count()}개")


if __name__ == "__main__":
    run_full_pipeline("https://books.toscrape.com")
