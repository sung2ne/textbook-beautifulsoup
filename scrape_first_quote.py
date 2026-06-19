import requests
from bs4 import BeautifulSoup

response = requests.get("https://quotes.toscrape.com")
soup = BeautifulSoup(response.text, "lxml")

first_quote = soup.find("div", class_="quote")
text = first_quote.find("span", class_="text").get_text()
author = first_quote.find("small", class_="author").get_text()

print(f'"{text}"')
print(f"— {author}")
