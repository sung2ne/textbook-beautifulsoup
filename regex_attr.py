import re
from bs4 import BeautifulSoup

html = """
<a href="/products/100">상품 100</a>
<a href="/products/200">상품 200</a>
<a href="/about">소개</a>
<a href="/products/300/details">상세</a>
"""

soup = BeautifulSoup(html, "lxml")

# href가 /products/숫자 패턴
product_links = soup.find_all("a", href=re.compile(r"^/products/\d+$"))
for a in product_links:
    print(a["href"])
# /products/100
# /products/200
