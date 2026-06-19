from bs4 import BeautifulSoup

broken_html = """
<html>
<body>
    <p>닫는 태그 없음
    <p>두 번째 p
</body>
</html>
"""

for parser in ["html.parser", "lxml", "html5lib"]:
    try:
        soup = BeautifulSoup(broken_html, parser)
        print(f"\n--- {parser} ---")
        for p in soup.find_all("p"):
            print(repr(p))
    except Exception as e:
        print(f"\n--- {parser}: 에러 {e} ---")
