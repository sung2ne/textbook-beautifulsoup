import requests

response = requests.get("https://target-site.com")

# 받은 HTML을 파일로 저장
with open("debug.html", "w", encoding="utf-8") as f:
    f.write(response.text)

# 또는 출력
print(response.text[:2000])
