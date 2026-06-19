import json
from pathlib import Path
from datetime import datetime, timedelta
import arxiv


SEEN_FILE = Path("data/seen_arxiv_ids.json")


def load_seen() -> set:
    if SEEN_FILE.exists():
        return set(json.loads(SEEN_FILE.read_text()))
    return set()


def save_seen(seen: set):
    SEEN_FILE.parent.mkdir(exist_ok=True)
    SEEN_FILE.write_text(json.dumps(list(seen)))


def daily_new_papers(queries: list[str]):
    seen = load_seen()
    new_papers = []

    for query in queries:
        search = arxiv.Search(
            query=query,
            max_results=30,
            sort_by=arxiv.SortCriterion.SubmittedDate,
        )
        for paper in search.results():
            aid = paper.entry_id.split("/")[-1]
            if aid in seen:
                continue
            new_papers.append(paper)
            seen.add(aid)

    save_seen(seen)
    return new_papers


# 매일 실행
new = daily_new_papers([
    "cat:cs.LG AND ti:retrieval-augmented",
    "cat:cs.CL AND ti:embedding",
])

print(f"신규 논문 {len(new)}편")
for p in new[:10]:
    print(f"- {p.title}")
