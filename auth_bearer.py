import requests

TOKEN = "your_personal_access_token_here"

headers = {"Authorization": f"Bearer {TOKEN}"}
response = requests.get("https://api.github.com/user", headers=headers)
print(response.json())
