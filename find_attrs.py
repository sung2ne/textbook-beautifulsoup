from bs4 import BeautifulSoup

html = """
<div class="article">기사 본문</div>
<div class="comment">댓글 1</div>
<div class="comment featured">댓글 2 (강조)</div>
<a id="main-link" href="/main">메인</a>
<a href="/sub">서브</a>
"""

soup = BeautifulSoup(html, "lxml")

# class로 찾기 (class_는 끝에 언더스코어 — class가 파이썬 예약어이므로)
print(soup.find_all("div", class_="article"))
print(soup.find_all("div", class_="comment"))      # featured 포함된 것도 매칭됨
print(soup.find_all("div", class_="featured"))

# id로 찾기
print(soup.find("a", id="main-link"))

# 여러 속성
print(soup.find("a", attrs={"id": "main-link", "href": "/main"}))
