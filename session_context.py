import requests

with requests.Session() as session:
    session.headers.update({"User-Agent": "Mozilla/5.0 ..."})
    response = session.get("https://quotes.toscrape.com")
    # 작업 ...
# with 블록을 벗어나면 session 자동 종료
