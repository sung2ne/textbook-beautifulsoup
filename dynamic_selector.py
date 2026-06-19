import requests
from bs4 import BeautifulSoup

response = requests.get("https://quotes.toscrape.com")
soup = BeautifulSoup(response.content, "lxml")

for tag_name in ["text", "author", "tag"]:
    selector = f"div.quote span.{tag_name}, div.quote small.{tag_name}, div.quote a.{tag_name}"
    elements = soup.select(selector)
    print(f"{tag_name}: {len(elements)}개")
