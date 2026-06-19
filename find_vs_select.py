import requests
from bs4 import BeautifulSoup

response = requests.get("https://quotes.toscrape.com")
soup = BeautifulSoup(response.content, "lxml")

# find 버전
quotes_find = soup.find_all("div", class_="quote")
for q in quotes_find:
    text = q.find("span", class_="text").get_text(strip=True)
    print(text[:50])

print("---")

# select 버전
quotes_select = soup.select("div.quote")
for q in quotes_select:
    text = q.select_one("span.text").get_text(strip=True)
    print(text[:50])
