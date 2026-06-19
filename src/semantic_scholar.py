def get_citations(paper_id: str, limit: int = 100) -> list[dict]:
    """이 논문을 인용한 논문들."""
    response = requests.get(
        f"{BASE}/paper/{paper_id}/citations",
        params={
            "limit": limit,
            "fields": "title,authors,year,citationCount",
        },
        timeout=15,
    )
    return response.json()["data"]


def get_references(paper_id: str, limit: int = 100) -> list[dict]:
    """이 논문이 참조한 논문들."""
    response = requests.get(
        f"{BASE}/paper/{paper_id}/references",
        params={
            "limit": limit,
            "fields": "title,authors,year,citationCount",
        },
        timeout=15,
    )
    return response.json()["data"]


# 사용
paper_id = "10.1145/3534678.3539019"
citations = get_citations(paper_id)
references = get_references(paper_id)

print(f"이 논문을 인용한 논문: {len(citations)}편")
print(f"이 논문이 참조한 논문: {len(references)}편")
