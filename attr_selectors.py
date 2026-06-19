from bs4 import BeautifulSoup

html = """
<a href="https://example.com" data-type="external">외부</a>
<a href="/about" data-type="internal">내부</a>
<a href="mailto:test@example.com" data-type="email">이메일</a>
<a href="https://example.com/files/doc.pdf">PDF</a>
"""

soup = BeautifulSoup(html, "lxml")

# 외부 링크만
print(soup.select("a[data-type='external']"))

# PDF 링크
print(soup.select("a[href$='.pdf']"))

# 이메일 링크
print(soup.select("a[href^='mailto:']"))

# https로 시작하는 모든 링크
print(soup.select("a[href^='https']"))
