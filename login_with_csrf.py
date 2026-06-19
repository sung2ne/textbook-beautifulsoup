import requests
from bs4 import BeautifulSoup


def login(session, login_url, username, password):
    # 1단계: 로그인 폼 페이지에서 CSRF 토큰 추출
    response = session.get(login_url)
    soup = BeautifulSoup(response.text, "lxml")

    csrf_input = soup.find("input", {"name": "csrf_token"})
    if not csrf_input:
        raise Exception("CSRF 토큰을 찾을 수 없음")

    csrf_token = csrf_input["value"]

    # 2단계: 토큰 포함해 로그인
    response = session.post(login_url, data={
        "csrf_token": csrf_token,
        "username": username,
        "password": password,
    })

    return response


# 사용
session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0 ..."})

response = login(session, "https://quotes.toscrape.com/login", "admin", "admin")

# 로그인 성공 확인
if "Logout" in response.text:
    print("로그인 성공")
