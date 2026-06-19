from datetime import date
from src.models import Paper, Author


def parse_date(date_parts):
    if not date_parts:
        return None
    parts = date_parts[0]
    if len(parts) == 1:
        return date(parts[0], 1, 1)
    elif len(parts) == 2:
        return date(parts[0], parts[1], 1)
    elif len(parts) == 3:
        return date(parts[0], parts[1], parts[2])
    return None


def crossref_to_paper(work: dict) -> Paper:
    authors = []
    for a in work.get("author", []):
        name = f"{a.get('given', '')} {a.get('family', '')}".strip()
        if not name:
            continue
        affiliation = None
        if a.get("affiliation"):
            affiliation = a["affiliation"][0].get("name") if a["affiliation"] else None
        authors.append(Author(name=name, affiliation=affiliation, orcid=a.get("ORCID")))

    return Paper(
        title=work["title"][0] if work.get("title") else "Untitled",
        abstract=work.get("abstract"),
        authors=authors,
        doi=work.get("DOI"),
        published_date=parse_date(work.get("published", {}).get("date-parts") or
                                   work.get("created", {}).get("date-parts")),
        venue=work.get("container-title", [None])[0] if work.get("container-title") else None,
        citations_count=work.get("is-referenced-by-count"),
    )
