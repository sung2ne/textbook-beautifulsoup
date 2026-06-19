import requests
from bs4 import BeautifulSoup

html = """
<div class="product">
    <h3>상품 A</h3>
    <p class="price">1,000원</p>
</div>
<div class="product">
    <h3>상품 B</h3>
    <p class="price">2,000원</p>
</div>
<div class="product">
    <h3>상품 C</h3>
    <p class="price">3,000원</p>
</div>
"""

soup = BeautifulSoup(html, "lxml")

# "상품 B"라는 텍스트를 가진 h3를 찾고, 그 부모 product div를 가져옴
target_h3 = soup.find("h3", string="상품 B")
target_card = target_h3.find_parent("div", class_="product")
price = target_card.find("p", class_="price").get_text(strip=True)
print(price)  # '2,000원'
