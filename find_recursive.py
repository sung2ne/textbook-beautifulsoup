from bs4 import BeautifulSoup

html = """
<div>
    <p>직계 자식 p</p>
    <section>
        <p>손자 p</p>
    </section>
</div>
"""

soup = BeautifulSoup(html, "lxml")
div = soup.div

# 기본 (재귀)
print(len(div.find_all("p")))           # 2

# 직계만
print(len(div.find_all("p", recursive=False)))  # 1
