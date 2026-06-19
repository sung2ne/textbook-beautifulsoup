import requests

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 ...",
    "Accept-Language": "ko-KR,ko;q=0.9",
})

# 모든 요청이 위 헤더를 가짐
session.get("https://quotes.toscrape.com")
session.get("https://quotes.toscrape.com/page/2/")
session.get("https://quotes.toscrape.com/page/3/")
