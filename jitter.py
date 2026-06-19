import random
import time


def polite_sleep(base=1.0, jitter=0.5):
    """base 초 ± jitter 만큼 잠자기."""
    delay = base + random.uniform(-jitter, jitter)
    time.sleep(max(0.1, delay))


# 사용
for url in urls:
    response = requests.get(url)
    process(response)
    polite_sleep(base=1.5, jitter=0.5)  # 1.0~2.0초
