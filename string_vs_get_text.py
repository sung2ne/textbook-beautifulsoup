from bs4 import BeautifulSoup

html1 = "<p>단순 텍스트</p>"
html2 = "<p>안녕<span>중첩</span>하세요</p>"
html3 = "<p></p>"

soup1 = BeautifulSoup(html1, "lxml").p
soup2 = BeautifulSoup(html2, "lxml").p
soup3 = BeautifulSoup(html3, "lxml").p

# .string
print(repr(soup1.string))  # '단순 텍스트'
print(repr(soup2.string))  # None ⚠ — 자식이 여럿이면 None
print(repr(soup3.string))  # None

# .get_text()
print(repr(soup1.get_text()))  # '단순 텍스트'
print(repr(soup2.get_text()))  # '안녕중첩하세요' — 모두 합침
print(repr(soup3.get_text()))  # ''
