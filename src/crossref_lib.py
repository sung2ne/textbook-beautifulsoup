from habanero import Crossref

cr = Crossref(mailto="research@example.com")  # polite pool

# DOI로
result = cr.works(ids="10.1145/3534678.3539019")
print(result["message"]["title"][0])

# 검색
results = cr.works(query="BeautifulSoup", limit=5)
for item in results["message"]["items"]:
    print(item["title"][0])
