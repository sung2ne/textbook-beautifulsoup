import requests
from bs4 import BeautifulSoup

# 1) 문자열
html_str = "<html><body><p>Hello</p></body></html>"
soup = BeautifulSoup(html_str, "lxml")

# 2) 바이트 (requests.content 등)
response = requests.get("https://quotes.toscrape.com")
soup = BeautifulSoup(response.content, "lxml")

# 3) 파일 객체
with open("page.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "lxml")
