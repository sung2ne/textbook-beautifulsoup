def to_bibtex(paper) -> str:
    key = (paper.authors[0].name.split()[-1] + str(paper.published_date.year)) if paper.authors and paper.published_date else "unknown"
    authors = " and ".join(a.name for a in paper.authors)

    fields = []
    fields.append(f"  title = {{{paper.title}}}")
    fields.append(f"  author = {{{authors}}}")
    if paper.published_date:
        fields.append(f"  year = {{{paper.published_date.year}}}")
    if paper.venue:
        fields.append(f"  journal = {{{paper.venue}}}")
    if paper.doi:
        fields.append(f"  doi = {{{paper.doi}}}")

    body = ",\n".join(fields)
    return f"@article{{{key},\n{body}\n}}"


# 사용
print(to_bibtex(paper))
