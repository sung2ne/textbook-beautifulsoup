from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct


class QdrantStore:
    def __init__(self, url: str = "http://localhost:6333", collection: str = "wiki"):
        self.client = QdrantClient(url=url)
        self.collection_name = collection

        # 컬렉션 생성 (없으면)
        if not self.client.collection_exists(collection):
            self.client.create_collection(
                collection_name=collection,
                vectors_config=VectorParams(size=768, distance=Distance.COSINE),
            )

    def add_chunks(self, chunks):
        points = [PointStruct(
            id=c.chunk_id,
            vector=c.embedding,
            payload={
                "url": str(c.source_url),
                "title": c.title,
                "text": c.text,
                "chunk_index": c.chunk_index,
                **c.metadata,
            },
        ) for c in chunks]

        self.client.upsert(collection_name=self.collection_name, points=points)

    def search(self, query_embedding, n_results: int = 5):
        hits = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_embedding,
            limit=n_results,
        )
        return [{"id": h.id, "score": h.score, **h.payload} for h in hits]
