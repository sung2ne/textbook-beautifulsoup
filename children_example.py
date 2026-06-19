from bs4 import BeautifulSoup

html = """
<div>
    <p>p1</p>
    <section>
        <p>p2 (손자)</p>
    </section>
</div>
"""

soup = BeautifulSoup(html, "lxml")
div = soup.div

print("직계 자식:")
for child in div.children:
    if child.name:  # NavigableString 제외
        print(f"  {child.name}")

print("\n모든 후손:")
for desc in div.descendants:
    if desc.name:
        print(f"  {desc.name}")
