import requests
import time

API_KEY = "your_2captcha_api_key"

def solve_recaptcha_v2(site_key, page_url):
    # 작업 요청
    response = requests.post("http://2captcha.com/in.php", data={
        "key": API_KEY,
        "method": "userrecaptcha",
        "googlekey": site_key,
        "pageurl": page_url,
    })
    captcha_id = response.text.split("|")[1]

    # 결과 polling
    for _ in range(30):
        time.sleep(5)
        response = requests.get(
            f"http://2captcha.com/res.php?key={API_KEY}&action=get&id={captcha_id}"
        )
        if "OK|" in response.text:
            return response.text.split("|")[1]

    raise Exception("CAPTCHA 해결 타임아웃")


# 사용
token = solve_recaptcha_v2("6Le-xxxxxxxxxxxx", "https://example.com/login")
# 이 token을 폼의 g-recaptcha-response에 채워넣고 제출
