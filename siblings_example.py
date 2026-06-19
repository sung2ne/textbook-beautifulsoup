from bs4 import BeautifulSoup

html = """
<table>
    <tr><th>가격</th><td>10,000원</td></tr>
    <tr><th>재고</th><td>5개</td></tr>
</table>
"""

soup = BeautifulSoup(html, "lxml")

# "가격" 텍스트의 부모 th를 찾고, 그 다음 형제 td
price_label = soup.find("th", string="가격")
print(price_label.next_sibling.next_sibling.get_text())
# '10,000원'
