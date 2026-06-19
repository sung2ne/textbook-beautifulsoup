from bs4 import BeautifulSoup

html = '<a href="https://example.com" class="link active" id="main" data-id="42">클릭</a>'
soup = BeautifulSoup(html, "lxml")
a = soup.a

# 1) 인덱스 접근
print(a["href"])         # 'https://example.com'

# 2) get 메소드
print(a.get("href"))     # 'https://example.com'
print(a.get("missing"))  # None
print(a.get("missing", "default"))  # 'default'

# 3) attrs dict
print(a.attrs)
# {'href': '...', 'class': ['link', 'active'], 'id': 'main', 'data-id': '42'}

# 4) has_attr
print(a.has_attr("href"))     # True
print(a.has_attr("missing"))  # False
