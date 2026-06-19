import requests

# 명시적으로 dict 전달
response = requests.get(
    "https://httpbin.org/get",
    params={"q": "BeautifulSoup", "page": 2, "lang": "ko"}
)
print(response.url)
# https://httpbin.org/get?q=BeautifulSoup&page=2&lang=ko
print(response.json()["args"])
# {'lang': 'ko', 'page': '2', 'q': 'BeautifulSoup'}
