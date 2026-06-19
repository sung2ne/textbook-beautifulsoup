from bs4 import BeautifulSoup

html = """
<div>
    <h1>제목</h1>
    <section>
        <p>본문 1</p>
        <p>본문 2</p>
    </section>
    <footer>꼬리</footer>
</div>
"""

soup = BeautifulSoup(html, "lxml")
h1 = soup.h1

# 다음 요소 (자식·형제 무관하게 다음 노드)
elem = h1.next_element
while elem:
    if elem.name:
        print(elem.name)
    elem = elem.next_element if elem.name else elem.next_element
