from bs4 import BeautifulSoup

html = "<p>안녕하세요</p>"
soup = BeautifulSoup(html, "lxml")
text = soup.p.string

print(type(text))      # <class 'bs4.element.NavigableString'>
print(text)            # '안녕하세요'
print(str(text))       # '안녕하세요' (순수 str로 변환)
print(text.parent)     # <p>...</p> (텍스트도 부모를 가짐)
