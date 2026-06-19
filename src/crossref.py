import requests


BASE = "https://api.crossref.org"


def get_work_by_doi(doi: str) -> dict:
    headers = {"User-Agent": "MyAcademicTool/1.0 (mailto:research@example.com)"}
    response = requests.get(f"{BASE}/works/{doi}", headers=headers, timeout=15)
    response.raise_for_status()
    return response.json()["message"]


# 사용
doi = "10.1145/3534678.3539019"
work = get_work_by_doi(doi)

print(work["title"][0])
print("저자:", [a["family"] for a in work.get("author", [])])
print("연도:", work["created"]["date-parts"][0][0])
print("저널:", work.get("container-title", ["-"])[0])
print("출판사:", work.get("publisher"))
