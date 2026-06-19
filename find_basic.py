from bs4 import BeautifulSoup

html = """
<html><body>
    <h1>제목</h1>
    <p class="intro">소개 단락</p>
    <p>일반 단락 1</p>
    <p>일반 단락 2</p>
    <a href="https://example.com">링크</a>
</body></html>
"""

soup = BeautifulSoup(html, "lxml")

# 첫 번째 매칭
print(soup.find("p"))
# <p class="intro">소개 단락</p>

# 모든 매칭 (리스트)
print(soup.find_all("p"))
# [<p class="intro">소개 단락</p>, <p>일반 단락 1</p>, <p>일반 단락 2</p>]

# 매칭 없음
print(soup.find("h2"))      # None
print(soup.find_all("h2"))  # []
