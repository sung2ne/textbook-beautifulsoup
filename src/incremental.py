import json
from pathlib import Path


STATE_FILE = Path("state.json")


def load_state() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text())
    return {}


def save_state(state: dict):
    STATE_FILE.write_text(json.dumps(state, indent=2))


def needs_update(item: dict, state: dict) -> bool:
    url = item["url"]
    lastmod = item.get("lastmod")
    return lastmod and state.get(url) != lastmod


def crawl_incremental(sitemap_url: str):
    state = load_state()
    items = list(fetch_sitemap_urls(sitemap_url))

    to_crawl = [item for item in items if needs_update(item, state)]
    print(f"갱신 필요: {len(to_crawl)}/{len(items)}")

    for item in to_crawl:
        html = crawl_with_cache(item["url"])
        # ... 처리 ...
        state[item["url"]] = item["lastmod"]

    save_state(state)
