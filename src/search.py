from src.embed import Embedder
from src.vectordb.chroma import ChromaStore


def search(query: str, n_results: int = 5):
    embedder = Embedder()
    store = ChromaStore()
    query_emb = embedder.embed_text(query)
    return store.search(query_emb, n_results=n_results)


# 사용
results = search("Python으로 웹 스크래핑")
for r in results:
    print(f"[{r['distance']:.3f}] {r['metadata']['title']}")
    print(f"  {r['text'][:100]}...")
