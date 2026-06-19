from bs4 import BeautifulSoup

html = """
<div>
    <h1>제목</h1>
    <p>바로 뒤 단락</p>
    <p>다음 단락</p>
    <h2>소제목</h2>
    <p>소제목 뒤</p>
</div>
"""

soup = BeautifulSoup(html, "lxml")

# h1 바로 뒤 p (1개)
print(soup.select("h1 + p"))

# h1 뒤의 모든 형제 p (2개 — 소제목 뒤는 h2의 형제이므로 제외)
print(soup.select("h1 ~ p"))
