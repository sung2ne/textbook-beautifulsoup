import re
from bs4 import BeautifulSoup

html = """
<p>가격: 10,000원</p>
<p>가격: 20,500원</p>
<p>설명: 좋은 상품입니다.</p>
<p>가격: 무료</p>
"""

soup = BeautifulSoup(html, "lxml")

# "가격: 숫자,숫자원" 패턴의 텍스트
price_pattern = re.compile(r"가격: [\d,]+원")
price_texts = soup.find_all(string=price_pattern)
print(price_texts)
# ['가격: 10,000원', '가격: 20,500원']

# 매칭된 텍스트의 부모 태그
for text in price_texts:
    print(text.parent.name)  # p
