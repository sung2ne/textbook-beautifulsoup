import requests
import time


class TokenManager:
    def __init__(self, refresh_url, refresh_token):
        self.refresh_url = refresh_url
        self.refresh_token = refresh_token
        self.access_token = None
        self.expires_at = 0

    def get_token(self):
        if not self.access_token or time.time() > self.expires_at - 60:
            self._refresh()
        return self.access_token

    def _refresh(self):
        response = requests.post(self.refresh_url, json={
            "refresh_token": self.refresh_token,
            "grant_type": "refresh_token",
        })
        data = response.json()
        self.access_token = data["access_token"]
        self.expires_at = time.time() + data["expires_in"]


# 사용
tm = TokenManager("https://api.example.com/oauth/token", REFRESH_TOKEN)

def authenticated_get(url):
    return requests.get(url, headers={"Authorization": f"Bearer {tm.get_token()}"})
