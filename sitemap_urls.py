import requests
from bs4 import BeautifulSoup

response = requests.get("https://example.com/sitemap.xml")
soup = BeautifulSoup(response.content, "xml")

urls = [loc.get_text() for loc in soup.find_all("loc")]
print(f"{len(urls)}개 URL 발견")
