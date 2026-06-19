import requests
import time

URL = "https://quotes.toscrape.com/page/{}/"

# 비교 1: 매번 새 요청
start = time.time()
for i in range(1, 6):
    requests.get(URL.format(i))
print(f"개별 요청: {time.time() - start:.2f}초")

# 비교 2: Session
start = time.time()
with requests.Session() as session:
    for i in range(1, 6):
        session.get(URL.format(i))
print(f"Session: {time.time() - start:.2f}초")
