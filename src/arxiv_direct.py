import requests
from bs4 import BeautifulSoup


def search_arxiv(query: str, max_results: int = 10) -> list[dict]:
    response = requests.get(
        "http://export.arxiv.org/api/query",
        params={
            "search_query": f"all:{query}",
            "max_results": max_results,
            "sortBy": "relevance",
        },
        timeout=15,
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "xml")
    results = []

    for entry in soup.find_all("entry"):
        results.append({
            "arxiv_id": entry.id.get_text(strip=True).split("/")[-1],
            "title": entry.title.get_text(strip=True),
            "abstract": entry.summary.get_text(strip=True),
            "authors": [a.find("name").get_text(strip=True) for a in entry.find_all("author")],
            "published": entry.published.get_text(strip=True),
            "pdf_url": next(
                (link["href"] for link in entry.find_all("link") if link.get("title") == "pdf"),
                None
            ),
            "categories": [c["term"] for c in entry.find_all("category")],
        })

    return results


results = search_arxiv("BeautifulSoup web scraping", max_results=5)
for r in results:
    print(r["title"][:80])
