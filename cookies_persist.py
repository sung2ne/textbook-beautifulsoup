import pickle
import requests


def save_cookies(session, path):
    with open(path, "wb") as f:
        pickle.dump(session.cookies, f)


def load_cookies(session, path):
    with open(path, "rb") as f:
        session.cookies.update(pickle.load(f))


# 로그인 후 저장
session = requests.Session()
# ... 로그인 코드 ...
save_cookies(session, "session.pkl")

# --- 나중에 ---
new_session = requests.Session()
load_cookies(new_session, "session.pkl")
response = new_session.get("https://example.com/profile")
