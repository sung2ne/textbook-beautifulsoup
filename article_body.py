from bs4 import BeautifulSoup

html = """
<article>
    <h1>제목</h1>
    <p>첫 단락입니다.</p>
    <p>두 번째 단락도 있습니다.</p>
    <blockquote>인용문</blockquote>
    <p>마지막 단락입니다.</p>
</article>
"""

soup = BeautifulSoup(html, "lxml")
article = soup.article

# 방법 1: 단락 분리
body = article.get_text(separator="\n", strip=True)
print(body)

# 방법 2: 각 단락을 직접 모으기
paragraphs = [p.get_text(strip=True) for p in article.find_all(["p", "blockquote", "h1"])]
print("\n".join(paragraphs))
