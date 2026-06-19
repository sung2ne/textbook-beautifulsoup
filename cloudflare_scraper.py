import random
import time
from curl_cffi import requests
from tenacity import retry, stop_after_attempt, wait_exponential


IMPERSONATES = ["chrome120", "chrome119", "safari17_0"]


@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=5, max=60))
def fetch(url):
    impersonate = random.choice(IMPERSONATES)
    response = requests.get(
        url,
        impersonate=impersonate,
        timeout=20,
    )
    if response.status_code != 200:
        raise Exception(f"{response.status_code}: {url}")
    return response


# 사용
for url in urls:
    time.sleep(random.uniform(3, 8))  # 매너 페이스
    try:
        response = fetch(url)
        process(response)
    except Exception as e:
        print(f"포기: {e}")
