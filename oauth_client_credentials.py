import os
import requests

# 1단계: 토큰 발급
response = requests.post(
    "https://api.example.com/oauth/token",
    data={
        "grant_type": "client_credentials",
        "client_id": os.environ["CLIENT_ID"],
        "client_secret": os.environ["CLIENT_SECRET"],
    }
)
token_data = response.json()
access_token = token_data["access_token"]

# 2단계: 토큰으로 API 호출
headers = {"Authorization": f"Bearer {access_token}"}
response = requests.get("https://api.example.com/data", headers=headers)
print(response.json())
