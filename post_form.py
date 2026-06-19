import requests

response = requests.post(
    "https://httpbin.org/post",
    data={"username": "alice", "password": "secret"}
)
print(response.json()["form"])
# {'password': 'secret', 'username': 'alice'}
