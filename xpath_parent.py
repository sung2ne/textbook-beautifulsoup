from lxml import html

html_text = """
<table>
    <tr>
        <td>품명</td>
        <td>BS4</td>
    </tr>
    <tr>
        <td>가격</td>
        <td>무료</td>
    </tr>
</table>
"""

tree = html.fromstring(html_text)

# "품명"이라는 텍스트를 가진 td의 부모 tr 안의 두 번째 td
result = tree.xpath("//td[text()='품명']/../td[2]/text()")
print(result)  # ['BS4']

# 또는 같은 결과를 following-sibling으로
result = tree.xpath("//td[text()='품명']/following-sibling::td[1]/text()")
print(result)  # ['BS4']
