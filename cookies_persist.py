import pickle
import requests

session = requests.Session()

# 로그인 (생략)
# ... 로그인 로직 ...

# 쿠키 저장
with open("cookies.pkl", "wb") as f:
    pickle.dump(session.cookies, f)

# --- 다음 실행 ---
new_session = requests.Session()
with open("cookies.pkl", "rb") as f:
    new_session.cookies.update(pickle.load(f))

# 로그인 없이 보호된 페이지 접근
response = new_session.get("https://example.com/profile")
