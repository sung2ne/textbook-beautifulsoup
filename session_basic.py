import requests

session = requests.Session()

# 첫 요청 — 쿠키 받음
session.get("https://httpbin.org/cookies/set?token=secret")

# 두 번째 요청 — 쿠키 자동 첨부
response = session.get("https://httpbin.org/cookies")
print(response.json())
# {'cookies': {'token': 'secret'}}
