import sys
import bs4
import requests
import lxml

print("=" * 50)
print("Python 환경 점검")
print("=" * 50)
print(f"Python      : {sys.version.split()[0]}")
print(f"bs4         : {bs4.__version__}")
print(f"requests    : {requests.__version__}")
print(f"lxml        : {lxml.__version__}")
print("=" * 50)

# 간단한 통합 동작 테스트
response = requests.get("https://httpbin.org/html")
soup = bs4.BeautifulSoup(response.text, "lxml")
title = soup.find("h1")
print(f"테스트 페이지 제목: {title.get_text() if title else '(없음)'}")
print("환경 점검 완료!")
