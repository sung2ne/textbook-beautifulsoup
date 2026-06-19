from bs4 import BeautifulSoup

html = """
<article>
    <header>
        <h1>제목</h1>
    </header>
    <div class="body">
        <p>본문</p>
    </div>
</article>
"""

soup = BeautifulSoup(html, "lxml")
h1 = soup.h1

# 바로 위 부모
print(h1.parent.name)  # 'header'

# 모든 조상을 위로
for ancestor in h1.parents:
    print(ancestor.name)
# header
# article
# body
# html
# [document]
