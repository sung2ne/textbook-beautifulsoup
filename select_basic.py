from bs4 import BeautifulSoup

html = """
<div class="quote">
    <span class="text">"명언 1"</span>
    <small class="author">작가 A</small>
</div>
<div class="quote">
    <span class="text">"명언 2"</span>
    <small class="author">작가 B</small>
</div>
"""

soup = BeautifulSoup(html, "lxml")

# 모든 매칭
quotes = soup.select("div.quote")
print(f"명언 {len(quotes)}개")

# 첫 매칭만
first = soup.select_one("div.quote")
print(first.select_one("span.text").get_text())
