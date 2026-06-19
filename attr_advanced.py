from bs4 import BeautifulSoup

html = """
<a href="https://example.com/products/123">상품</a>
<a href="https://example.com/about">소개</a>
<a href="https://example.com/files/manual.pdf">매뉴얼</a>
<a href="mailto:info@example.com">이메일</a>
<a href="tel:+82-2-123-4567">전화</a>
"""

soup = BeautifulSoup(html, "lxml")

# 시작 매칭 (^=)
print(len(soup.select("a[href^='mailto:']")))  # 1
print(len(soup.select("a[href^='https']")))    # 3

# 끝 매칭 ($=)
print(len(soup.select("a[href$='.pdf']")))     # 1

# 포함 매칭 (*=)
print(len(soup.select("a[href*='example.com']")))  # 3

# 대소문자 무시
print(len(soup.select("a[href^='HTTPS' i]")))  # 3
