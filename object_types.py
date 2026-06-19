from bs4 import BeautifulSoup, Tag, NavigableString

html = "<html><body><p>안녕<!-- 주석 -->하세요</p></body></html>"
soup = BeautifulSoup(html, "lxml")

print(type(soup))                # <class 'bs4.BeautifulSoup'>
print(type(soup.p))              # <class 'bs4.element.Tag'>
print(type(soup.p.string))       # <class 'bs4.element.NavigableString'>

# 각 자식 노드의 타입
for child in soup.p.children:
    print(type(child).__name__, repr(child))
