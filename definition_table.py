import requests
from bs4 import BeautifulSoup

html = """
<table>
    <tr><th>품명</th><td>BeautifulSoup4</td></tr>
    <tr><th>버전</th><td>4.12.3</td></tr>
    <tr><th>저자</th><td>Leonard Richardson</td></tr>
    <tr><th>라이선스</th><td>MIT</td></tr>
</table>
"""

soup = BeautifulSoup(html, "lxml")

info = {}
for row in soup.select("tr"):
    label = row.find("th")
    value = row.find("td")
    if label and value:
        info[label.get_text(strip=True)] = value.get_text(strip=True)

print(info)
# {'품명': 'BeautifulSoup4', '버전': '4.12.3', '저자': 'Leonard Richardson', '라이선스': 'MIT'}
