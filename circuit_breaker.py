import time


class CircuitBreaker:
    def __init__(self, failure_threshold=5, recovery_timeout=300):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.failures = 0
        self.open_time = None

    def is_open(self):
        if self.open_time and time.time() - self.open_time < self.recovery_timeout:
            return True
        return False

    def call(self, func, *args, **kwargs):
        if self.is_open():
            raise Exception("Circuit breaker is OPEN — 사이트가 응답 안 함")

        try:
            result = func(*args, **kwargs)
            self.failures = 0
            self.open_time = None
            return result
        except Exception:
            self.failures += 1
            if self.failures >= self.failure_threshold:
                self.open_time = time.time()
                print("Circuit breaker → OPEN")
            raise


# 사용
breaker = CircuitBreaker(failure_threshold=5, recovery_timeout=300)

for url in urls:
    try:
        response = breaker.call(requests.get, url)
    except Exception as e:
        print(f"실패: {e}")
