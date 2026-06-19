import requests
from bs4 import BeautifulSoup


URL = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
response = requests.get(URL)
soup = BeautifulSoup(response.content, "lxml")

print("--- 제목 ---")
print(soup.select_one("h1").get_text())

print("--- 가격 ---")
print(soup.select_one("p.price_color").get_text())

print("--- 재고 ---")
print(soup.select_one("p.availability").get_text(strip=True))

print("--- 이미지 ---")
img = soup.select_one("div#product_gallery img")
print(img.get("src") if img else None)
