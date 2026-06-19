from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com"
response = requests.get(BASE_URL)
soup = BeautifulSoup(response.content, "lxml")

for a in soup.find_all("a"):
    href = a.get("href")
    if href:
        absolute = urljoin(BASE_URL, href)
        print(absolute)
