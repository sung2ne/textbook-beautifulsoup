from bs4 import BeautifulSoup

html = """
<div class="card" data-price="1000">A</div>
<div class="card" data-price="3000">B</div>
<div class="card" data-price="5000">C</div>
"""

soup = BeautifulSoup(html, "lxml")

def expensive(tag):
    """가격이 2000원 이상인 카드."""
    if tag.name != "div":
        return False
    price = tag.get("data-price")
    return price is not None and int(price) >= 2000

results = soup.find_all(expensive)
for r in results:
    print(r.get_text(), r["data-price"])
# B 3000
# C 5000
