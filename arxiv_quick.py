import arxiv

search = arxiv.Search(
    query="BeautifulSoup web scraping",
    max_results=5,
    sort_by=arxiv.SortCriterion.Relevance,
)

for paper in search.results():
    print(f"{paper.title}")
    print(f"  저자: {', '.join(a.name for a in paper.authors)}")
    print(f"  연도: {paper.published.year}")
    print(f"  PDF: {paper.pdf_url}")
    print()
