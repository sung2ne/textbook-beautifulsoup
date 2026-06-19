import time
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com"

for page_num in range(1, 11):
    response = requests.get(f"{BASE_URL}/page/{page_num}/")
    if response.status_code != 200:
        break

    soup = BeautifulSoup(response.content, "lxml")
    print(f"페이지 {page_num}: {len(soup.select('div.quote'))}개")

    time.sleep(1)  # 1초 대기 (사이트마다 조정)
