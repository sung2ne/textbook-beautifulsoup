import os
import requests
from dotenv import load_dotenv

load_dotenv()  # .env를 환경 변수로 로드

TOKEN = os.environ["GITHUB_TOKEN"]
headers = {"Authorization": f"Bearer {TOKEN}"}

response = requests.get("https://api.github.com/user", headers=headers)
print(response.json()["login"])
