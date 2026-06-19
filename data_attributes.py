from bs4 import BeautifulSoup

html = """
<div class="product" data-product-id="123" data-price="29900" data-stock="5">
    상품 A
</div>
<div class="product" data-product-id="456" data-price="49000" data-stock="0">
    상품 B
</div>
"""

soup = BeautifulSoup(html, "lxml")

products = []
for div in soup.select("div.product"):
    products.append({
        "id": div["data-product-id"],
        "price": int(div["data-price"]),
        "stock": int(div["data-stock"]),
        "name": div.get_text(strip=True),
    })

for p in products:
    print(p)
