import requests
from bs4 import BeautifulSoup

LOGIN_URL = "https://quotes.toscrape.com/login"

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0 ..."})

# 1단계: 로그인 폼 페이지 가져와 csrf_token 추출
response = session.get(LOGIN_URL)
soup = BeautifulSoup(response.text, "lxml")
csrf_token = soup.find("input", {"name": "csrf_token"})["value"]

# 2단계: 로그인 POST
response = session.post(LOGIN_URL, data={
    "csrf_token": csrf_token,
    "username": "admin",
    "password": "admin",
})

# 3단계: 로그인 상태 확인
response = session.get("https://quotes.toscrape.com")
soup = BeautifulSoup(response.text, "lxml")
logout_link = soup.find("a", string=lambda t: t and "Logout" in t)

if logout_link:
    print("로그인 성공!")
else:
    print("로그인 실패")
