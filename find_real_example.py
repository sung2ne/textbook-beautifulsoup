import requests
from bs4 import BeautifulSoup

response = requests.get("https://quotes.toscrape.com")
soup = BeautifulSoup(response.content, "lxml")

quotes = soup.find_all("div", class_="quote")

for q in quotes:
    text = q.find("span", class_="text").get_text()
    author = q.find("small", class_="author").get_text()
    tags = [t.get_text() for t in q.find_all("a", class_="tag")]
    print(f"{author}: {text}")
    print(f"  태그: {', '.join(tags)}\n")
