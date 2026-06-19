import requests

# 받은 쿠키 확인
response = requests.get("https://httpbin.org/cookies/set?name=alice&age=20")
print(response.cookies)
# <RequestsCookieJar[<Cookie age=20 for httpbin.org/>, <Cookie name=alice for httpbin.org/>]>

# 보낼 쿠키 지정
response = requests.get(
    "https://httpbin.org/cookies",
    cookies={"name": "alice", "age": "20"}
)
print(response.json())
# {'cookies': {'age': '20', 'name': 'alice'}}
