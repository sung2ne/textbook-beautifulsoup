from bs4 import BeautifulSoup, SoupStrainer

only_links = SoupStrainer("a")

response_text = """
<html><body>
    <p>본문</p>
    <a href="/page1">링크 1</a>
    <a href="/page2">링크 2</a>
    <div>다른 내용</div>
</body></html>
"""

soup = BeautifulSoup(response_text, "lxml", parse_only=only_links)
print(soup)
