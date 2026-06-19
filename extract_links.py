import requests
from bs4 import BeautifulSoup

response = requests.get("https://quotes.toscrape.com")
soup = BeautifulSoup(response.content, "lxml")

# 모든 a 태그의 href
links = []
for a in soup.find_all("a"):
    href = a.get("href")
    if href:
        links.append(href)

print(f"링크 {len(links)}개")
for link in links[:5]:
    print(link)
