from ratelimit import limits, sleep_and_retry
import requests


@sleep_and_retry
@limits(calls=10, period=60)  # 분당 10회까지
def fetch(url):
    return requests.get(url)


for url in urls:
    response = fetch(url)
    # ... 처리 ...
