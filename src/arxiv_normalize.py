from datetime import date
from src.models import Paper, Author


def arxiv_to_paper(result: arxiv.Result) -> Paper:
    return Paper(
        title=result.title,
        abstract=result.summary,
        authors=[Author(name=a.name) for a in result.authors],
        arxiv_id=result.entry_id.split("/")[-1],
        doi=result.doi,
        published_date=result.published.date(),
        pdf_url=result.pdf_url,
        keywords=result.categories,
    )
