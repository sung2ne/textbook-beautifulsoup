import re
from bs4 import BeautifulSoup

html = """
<p>안녕하세요</p>
<p>반갑습니다</p>
<p>안녕히 계세요</p>
"""

soup = BeautifulSoup(html, "lxml")

# 정확한 텍스트 매칭
print(soup.find_all(string="반갑습니다"))

# 정규표현식
print(soup.find_all(string=re.compile("안녕")))
# ['안녕하세요', '안녕히 계세요']

# 텍스트가 매칭되는 부모 태그 찾기
parents = [t.parent for t in soup.find_all(string=re.compile("안녕"))]
print(parents)
