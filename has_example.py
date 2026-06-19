from bs4 import BeautifulSoup

html = """
<div class="card">
    <h3>제목 A</h3>
    <img src="a.jpg">
</div>
<div class="card">
    <h3>제목 B</h3>
</div>
<div class="card">
    <h3>제목 C</h3>
    <img src="c.jpg">
</div>
"""

soup = BeautifulSoup(html, "lxml")

# 이미지가 있는 카드만
cards_with_image = soup.select("div.card:has(img)")
for card in cards_with_image:
    print(card.select_one("h3").get_text())
# 제목 A
# 제목 C

# 이미지가 없는 카드
cards_without_image = soup.select("div.card:not(:has(img))")
for card in cards_without_image:
    print(card.select_one("h3").get_text())
# 제목 B
