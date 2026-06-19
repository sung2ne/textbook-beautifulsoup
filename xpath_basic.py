from lxml import html

html_text = """
<div>
    <h1>제목</h1>
    <p class="intro">소개</p>
    <p>일반 1</p>
    <p>일반 2</p>
    <a href="/about">소개 페이지</a>
</div>
"""

tree = html.fromstring(html_text)

# 모든 p
ps = tree.xpath("//p")
print(len(ps))  # 3

# class가 intro인 p
intro = tree.xpath("//p[@class='intro']")
print(intro[0].text)  # '소개'

# href 추출
href = tree.xpath("//a/@href")
print(href)  # ['/about']

# 텍스트 추출
text = tree.xpath("//h1/text()")
print(text)  # ['제목']
