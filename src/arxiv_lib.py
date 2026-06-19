import arxiv


def search(query: str, max_results: int = 10) -> list[arxiv.Result]:
    search = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.SubmittedDate,
        sort_order=arxiv.SortOrder.Descending,
    )
    return list(search.results())


# 사용
for paper in search("transformer language model"):
    print(f"{paper.published.date()} | {paper.title[:60]}")
    print(f"  {paper.entry_id}")
