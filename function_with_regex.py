import re
from bs4 import BeautifulSoup

html = """
<a href="https://example.com/1.pdf">PDF 1</a>
<a href="https://example.com/2.jpg">이미지</a>
<a href="https://example.com/3.PDF">PDF 3 (대문자)</a>
<a href="/local.pdf">로컬 PDF</a>
"""

soup = BeautifulSoup(html, "lxml")

def is_external_pdf(tag):
    if tag.name != "a":
        return False
    href = tag.get("href", "")
    return href.startswith(("http://", "https://")) and href.lower().endswith(".pdf")

results = soup.find_all(is_external_pdf)
for a in results:
    print(a["href"])
# https://example.com/1.pdf
# https://example.com/3.PDF
