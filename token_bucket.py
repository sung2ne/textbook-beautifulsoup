import time
from collections import deque


class RateLimiter:
    def __init__(self, max_calls: int, period: float):
        self.max_calls = max_calls
        self.period = period
        self.timestamps = deque()

    def acquire(self):
        now = time.time()
        # 오래된 기록 제거
        while self.timestamps and now - self.timestamps[0] > self.period:
            self.timestamps.popleft()

        if len(self.timestamps) >= self.max_calls:
            sleep_time = self.period - (now - self.timestamps[0])
            time.sleep(max(0, sleep_time))

        self.timestamps.append(time.time())


# 사용
limiter = RateLimiter(max_calls=5, period=60.0)  # 분당 5회

for url in urls:
    limiter.acquire()
    response = requests.get(url)
