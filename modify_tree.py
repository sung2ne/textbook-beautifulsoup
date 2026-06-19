from bs4 import BeautifulSoup

html = """
<article>
    <p>본문 단락</p>
    <div class="ad">광고입니다</div>
    <p>다음 단락</p>
</article>
"""

soup = BeautifulSoup(html, "lxml")

# 광고 div 제거
for ad in soup.find_all("div", class_="ad"):
    ad.decompose()

print(soup.article.prettify())
