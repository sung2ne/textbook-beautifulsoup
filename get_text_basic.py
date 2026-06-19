from bs4 import BeautifulSoup

html = """
<div>
    <h2>제목</h2>
    <p>첫 번째 <strong>강조</strong> 단락</p>
    <p>두 번째 단락</p>
</div>
"""

soup = BeautifulSoup(html, "lxml")
div = soup.div

# 기본
print(repr(div.get_text()))
# '\n    제목\n    첫 번째 강조 단락\n    두 번째 단락\n'
