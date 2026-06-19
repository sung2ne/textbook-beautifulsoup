from bs4 import BeautifulSoup

html = """
<ul>
    <li>1번</li>
    <li>2번</li>
    <li>3번</li>
    <li>4번</li>
    <li>5번</li>
</ul>
"""

soup = BeautifulSoup(html, "lxml")

# 2번째 자식
print(soup.select("li:nth-child(2)"))   # [<li>2번</li>]

# 홀수번째
print([li.get_text() for li in soup.select("li:nth-child(odd)")])
# ['1번', '3번', '5번']

# 짝수번째
print([li.get_text() for li in soup.select("li:nth-child(even)")])

# 처음 3개
print([li.get_text() for li in soup.select("li:nth-child(-n+3)")])
# ['1번', '2번', '3번']

# 3번째부터 끝까지
print([li.get_text() for li in soup.select("li:nth-child(n+3)")])
