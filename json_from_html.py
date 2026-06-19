import json
from bs4 import BeautifulSoup

# 받은 HTML
soup = BeautifulSoup(html, "lxml")

data_script = soup.find("script", id="__NEXT_DATA__")
if data_script:
    data = json.loads(data_script.string)
    products = data["pageProps"]["products"]
    for p in products:
        print(p["name"], p["price"])
