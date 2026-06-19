from src.crossref_normalize import crossref_to_paper
from src.crossref import get_work_by_doi
from src.semantic_scholar import get_citations as s2_citations


def full_paper_info(doi: str) -> dict:
    work = get_work_by_doi(doi)
    paper = crossref_to_paper(work)

    # CrossRef에서 못 받은 인용 정보를 Semantic Scholar로 보강
    try:
        s2_data = s2_citations(doi, limit=20)
        paper.metadata = {"top_citing_papers": [c["citingPaper"]["title"] for c in s2_data[:5]]}
    except Exception:
        pass

    return paper.model_dump()


print(full_paper_info("10.1145/3534678.3539019"))
