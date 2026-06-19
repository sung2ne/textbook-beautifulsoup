from bs4 import BeautifulSoup, Comment

html = "<p>본문 <!-- 이건 주석 --> 끝</p>"
soup = BeautifulSoup(html, "lxml")

# 주석만 찾기
for comment in soup.find_all(string=lambda t: isinstance(t, Comment)):
    print(repr(comment))
# ' 이건 주석 '

# get_text는 주석을 포함하지 않음
print(soup.p.get_text())
# '본문  끝'
