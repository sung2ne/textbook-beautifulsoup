import requests
from bs4 import BeautifulSoup

response = requests.get("https://quotes.toscrape.com")
soup = BeautifulSoup(response.content, "lxml")

# 단계 1: 가장 넓은 컨테이너
print("1단계 — body의 div 개수:")
print(len(soup.select("body > div")))

# 단계 2: 가장 가까운 컨테이너
print("\n2단계 — quote 클래스를 가진 div:")
print(len(soup.select("div.quote")))

# 단계 3: 그 안의 span
print("\n3단계 — quote 안의 span:")
print(len(soup.select("div.quote span")))

# 단계 4: 원하는 selector
print("\n4단계 — text 클래스를 가진 span:")
print(len(soup.select("div.quote span.text")))
