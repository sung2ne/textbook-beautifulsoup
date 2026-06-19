import hashlib
import json
from pathlib import Path


CACHE_DIR = Path("embedding_cache")
CACHE_DIR.mkdir(exist_ok=True)


def cache_key(text: str, model_name: str) -> str:
    return hashlib.md5(f"{model_name}:{text}".encode()).hexdigest()


def get_cached_embedding(text: str, model_name: str) -> list[float] | None:
    key = cache_key(text, model_name)
    cache_file = CACHE_DIR / f"{key}.json"
    if cache_file.exists():
        return json.loads(cache_file.read_text())
    return None


def save_embedding_cache(text: str, model_name: str, embedding: list[float]):
    key = cache_key(text, model_name)
    cache_file = CACHE_DIR / f"{key}.json"
    cache_file.write_text(json.dumps(embedding))
