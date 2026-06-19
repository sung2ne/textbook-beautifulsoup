from bs4 import BeautifulSoup

html = """
<p>안녕하세요</p>
<p>반갑습니다</p>
<p>안녕히 계세요</p>
<p>좋은 하루</p>
"""

soup = BeautifulSoup(html, "lxml")

# "안녕"이 포함된 p
results = soup.select("p:-soup-contains('안녕')")
print([r.get_text() for r in results])
# ['안녕하세요', '안녕히 계세요']
