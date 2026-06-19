def analyze_field(query: str, year_from: int = 2020):
    results = search_papers(query, limit=100)

    # 연도별 집계
    from collections import defaultdict
    by_year = defaultdict(list)
    for p in results:
        if p.get("year", 0) >= year_from:
            by_year[p["year"]].append(p)

    print(f"=== '{query}' 동향 ({year_from}년 이후) ===")
    for year in sorted(by_year.keys()):
        papers = by_year[year]
        avg_citations = sum(p.get("citationCount", 0) for p in papers) / len(papers)
        top = max(papers, key=lambda p: p.get("citationCount", 0))
        print(f"{year}: {len(papers)}편, 평균 인용 {avg_citations:.1f}회")
        print(f"  최고: {top['title'][:60]} ({top['citationCount']}회)")


analyze_field("retrieval augmented generation", year_from=2020)
