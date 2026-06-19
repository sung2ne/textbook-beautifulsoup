from bs4 import BeautifulSoup

html = '<a href="https://example.com" class="link" id="main">클릭</a>'
soup = BeautifulSoup(html, "lxml")
a = soup.a

# 이름
print(a.name)         # 'a'

# 텍스트
print(a.string)       # '클릭'
print(a.get_text())   # '클릭'

# 속성 (dict처럼)
print(a["href"])      # 'https://example.com'
print(a.get("class")) # ['link']
print(a.attrs)        # {'href': '...', 'class': ['link'], 'id': 'main'}

# class는 항상 리스트 (여러 클래스 가능하므로)
print(a["class"])     # ['link']

# 존재하지 않는 속성
print(a.get("target"))             # None
print(a.get("target", "default"))  # 'default'
