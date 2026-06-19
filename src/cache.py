import hashlib
from pathlib import Path


CACHE_DIR = Path("cache")
CACHE_DIR.mkdir(exist_ok=True)


def cache_path(url: str) -> Path:
    key = hashlib.md5(url.encode()).hexdigest()
    return CACHE_DIR / f"{key}.html"


def cached_html(url: str) -> str | None:
    p = cache_path(url)
    if p.exists():
        return p.read_text(encoding="utf-8")
    return None


def save_to_cache(url: str, html: str):
    cache_path(url).write_text(html, encoding="utf-8")


def crawl_with_cache(url: str) -> str | None:
    cached = cached_html(url)
    if cached is not None:
        return cached
    response = requests.get(url, timeout=10)
    if response.status_code != 200:
        return None
    save_to_cache(url, response.text)
    return response.text
