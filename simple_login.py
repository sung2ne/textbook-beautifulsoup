import requests

session = requests.Session()

# 로그인
response = session.post("https://example.com/login", data={
    "username": "alice",
    "password": "secret",
})

# 보호된 페이지 접근
response = session.get("https://example.com/profile")
print(response.text[:200])
