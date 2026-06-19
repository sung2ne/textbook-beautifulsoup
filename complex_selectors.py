from bs4 import BeautifulSoup

html = """
<div class="container">
    <div class="card product">
        <h3>상품 A</h3>
        <p class="price">10,000원</p>
        <span class="badge sale">세일</span>
    </div>
    <div class="card product">
        <h3>상품 B</h3>
        <p class="price">20,000원</p>
    </div>
    <div class="card promotion">
        <h3>프로모션</h3>
    </div>
</div>
"""

soup = BeautifulSoup(html, "lxml")

# 세일 중인 상품의 이름
selector = "div.card.product:has(.badge.sale) h3"
results = soup.select(selector)
print([r.get_text() for r in results])
# ['상품 A']
