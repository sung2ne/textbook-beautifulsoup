from src.models import Chunk
from sentence_transformers import SentenceTransformer


class Embedder:
    def __init__(self, model_name: str = "jhgan/ko-sroberta-multitask"):
        self.model = SentenceTransformer(model_name)

    def embed_text(self, text: str) -> list[float]:
        return self.model.encode(text, convert_to_numpy=True).tolist()

    def embed_chunks(self, chunks: list[Chunk]) -> list[Chunk]:
        texts = [c.text for c in chunks]
        embeddings = self.model.encode(
            texts,
            batch_size=32,
            show_progress_bar=True,
            convert_to_numpy=True,
        )
        for chunk, emb in zip(chunks, embeddings):
            chunk.embedding = emb.tolist()
        return chunks
