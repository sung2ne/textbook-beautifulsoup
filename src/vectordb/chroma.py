from src.models import Chunk


class ChromaStore:
    def __init__(self, path: str = "./chroma_db", collection_name: str = "wiki"):
        self.client = chromadb.PersistentClient(path=path)
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"},
        )

    def add_chunks(self, chunks: list[Chunk]):
        if not chunks:
            return
        ids = [c.chunk_id for c in chunks]
        embeddings = [c.embedding for c in chunks]
        metadatas = [
            {
                "url": str(c.source_url),
                "title": c.title,
                "chunk_index": c.chunk_index,
                **{k: str(v) for k, v in c.metadata.items() if v},
            }
            for c in chunks
        ]
        documents = [c.text for c in chunks]

        self.collection.upsert(
            ids=ids,
            embeddings=embeddings,
            metadatas=metadatas,
            documents=documents,
        )

    def search(self, query_embedding: list[float], n_results: int = 5,
               where: dict = None) -> list[dict]:
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            where=where,
        )
        return [{
            "chunk_id": results["ids"][0][i],
            "text": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i],
        } for i in range(len(results["ids"][0]))]

    def count(self) -> int:
        return self.collection.count()

    def delete_by_url(self, url: str):
        self.collection.delete(where={"url": url})
