from sentence_transformers import SentenceTransformer
import numpy as np


def semantic_chunk(text: str, max_chars: int = 500) -> list[str]:
    model = SentenceTransformer("all-MiniLM-L6-v2")
    sentences = split_sentences(text)

    if len(sentences) < 2:
        return [text]

    embeddings = model.encode(sentences, convert_to_numpy=True)

    # 인접 문장 간 유사도
    similarities = [
        np.dot(embeddings[i], embeddings[i+1]) /
        (np.linalg.norm(embeddings[i]) * np.linalg.norm(embeddings[i+1]))
        for i in range(len(sentences) - 1)
    ]

    # 유사도가 낮은 지점을 경계로
    threshold = np.percentile(similarities, 25)  # 하위 25%

    chunks = []
    current = [sentences[0]]
    current_len = len(sentences[0])

    for i, sim in enumerate(similarities):
        next_sent = sentences[i + 1]
        if sim < threshold or current_len + len(next_sent) > max_chars:
            chunks.append(" ".join(current))
            current = [next_sent]
            current_len = len(next_sent)
        else:
            current.append(next_sent)
            current_len += len(next_sent)

    if current:
        chunks.append(" ".join(current))

    return chunks
