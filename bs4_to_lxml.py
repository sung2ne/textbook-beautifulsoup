import requests
from bs4 import BeautifulSoup
from lxml import etree

response = requests.get("https://quotes.toscrape.com")
soup = BeautifulSoup(response.content, "lxml")

# BS4 트리를 lxml로
lxml_tree = etree.HTML(str(soup))

# XPath로 명언 추출
texts = lxml_tree.xpath("//div[@class='quote']/span[@class='text']/text()")
authors = lxml_tree.xpath("//div[@class='quote']//small[@class='author']/text()")

for text, author in zip(texts[:3], authors[:3]):
    print(f"{author}: {text[:50]}")
