from bs4 import BeautifulSoup

html = """
<ul>
    <li>첫번째</li>
    <li>두번째</li>
    <li>세번째</li>
    <li>네번째</li>
</ul>
"""

soup = BeautifulSoup(html, "lxml")

# 첫 자식
print(soup.select("li:first-child"))

# 마지막 자식
print(soup.select("li:last-child"))

# n번째 자식 (1부터 시작)
print(soup.select("li:nth-child(2)"))    # 두번째

# 홀수번째
print(soup.select("li:nth-child(odd)"))

# 처음 3개
print(soup.select("li:nth-child(-n+3)"))
