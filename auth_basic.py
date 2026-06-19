import requests
from requests.auth import HTTPBasicAuth

# 방법 1: HTTPBasicAuth 객체
response = requests.get(
    "https://httpbin.org/basic-auth/alice/secret",
    auth=HTTPBasicAuth("alice", "secret")
)
print(response.status_code)  # 200

# 방법 2: tuple 단축 표기
response = requests.get(
    "https://httpbin.org/basic-auth/alice/secret",
    auth=("alice", "secret")
)
print(response.status_code)  # 200
