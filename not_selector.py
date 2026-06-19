from bs4 import BeautifulSoup

html = """
<ul>
    <li class="active">활성</li>
    <li>일반 1</li>
    <li>일반 2</li>
    <li class="disabled">비활성</li>
</ul>
"""

soup = BeautifulSoup(html, "lxml")

# active와 disabled 빼고
results = soup.select("li:not(.active):not(.disabled)")
print([r.get_text() for r in results])
# ['일반 1', '일반 2']
