from bs4 import BeautifulSoup

html = """
<article class="post" data-published="2026">
    <h2>2026년 글</h2>
    <p>본문...</p>
    <div class="tags">
        <span class="tag">파이썬</span>
        <span class="tag">스크래핑</span>
    </div>
</article>
<article class="post" data-published="2025">
    <h2>2025년 글</h2>
    <p>본문...</p>
</article>
<article class="post" data-published="2026">
    <h2>2026년 다른 글</h2>
    <p>본문...</p>
    <div class="tags">
        <span class="tag">자바</span>
    </div>
</article>
"""

soup = BeautifulSoup(html, "lxml")

# 2026년에 출간되고 "파이썬" 태그가 있는 글
selector = "article.post[data-published='2026']:has(.tag:-soup-contains-own('파이썬'))"
results = soup.select(selector)

for r in results:
    print(r.select_one("h2").get_text())
# 2026년 글
