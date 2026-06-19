from bs4 import BeautifulSoup

html = """
<article>
    <h1>제목</h1>
    <p>본문 1</p>
    <p>본문 2</p>
    <section>
        <h2>섹션</h2>
        <p>섹션 본문</p>
    </section>
</article>
"""

soup = BeautifulSoup(html, "lxml")

# article 안의 모든 p (자손 결합자)
print(len(soup.select("article p")))   # 3

# article 직계 자식인 p
print(len(soup.select("article > p"))) # 2

# h1 바로 뒤의 p (인접 형제)
print(len(soup.select("h1 + p")))      # 1

# h1 뒤에 오는 형제 p (일반 형제)
print(len(soup.select("h1 ~ p")))      # 2
