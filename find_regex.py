import re
from bs4 import BeautifulSoup

html = """
<h1>제목 1</h1>
<h2>제목 2</h2>
<h3>제목 3</h3>
<p>본문</p>
"""

soup = BeautifulSoup(html, "lxml")

# h로 시작하는 모든 태그
headers = soup.find_all(re.compile(r"^h\d$"))
for h in headers:
    print(h.name, h.get_text())

# href가 /products/로 시작하는 a
links = soup.find_all("a", href=re.compile(r"^/products/"))
