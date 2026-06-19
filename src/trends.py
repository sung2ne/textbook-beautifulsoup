from collections import Counter
import arxiv


def keyword_trends(category: str, max_papers: int = 500) -> Counter:
    search = arxiv.Search(
        query=f"cat:{category}",
        max_results=max_papers,
        sort_by=arxiv.SortCriterion.SubmittedDate,
    )

    word_counter = Counter()
    for paper in search.results():
        # 제목·요약의 명사 추출 (간단 휴리스틱)
        words = (paper.title + " " + paper.summary).lower().split()
        word_counter.update(w for w in words if len(w) >= 5)

    return word_counter


top_words = keyword_trends("cs.LG", max_papers=200).most_common(20)
for word, count in top_words:
    print(f"{word}: {count}")
