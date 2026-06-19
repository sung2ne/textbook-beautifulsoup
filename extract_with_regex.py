import re
from bs4 import BeautifulSoup

html = """
<div class="product">
    <h3>BeautifulSoup4 가이드</h3>
    <p class="price">₩29,900 (10% 할인 적용가)</p>
    <p class="meta">출간일: 2026-03-15 | 페이지: 320p</p>
</div>
"""

soup = BeautifulSoup(html, "lxml")

# 가격에서 숫자만
price_text = soup.select_one("p.price").get_text()
price_match = re.search(r"₩([\d,]+)", price_text)
price = int(price_match.group(1).replace(",", "")) if price_match else None
print(price)  # 29900

# meta에서 출간일과 페이지 수
meta = soup.select_one("p.meta").get_text()
date_match = re.search(r"출간일:\s*(\d{4}-\d{2}-\d{2})", meta)
pages_match = re.search(r"페이지:\s*(\d+)p", meta)

print(date_match.group(1) if date_match else None)   # 2026-03-15
print(int(pages_match.group(1)) if pages_match else None)  # 320
