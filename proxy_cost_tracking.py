from collections import defaultdict


class ProxyMetrics:
    def __init__(self):
        self.requests = defaultdict(int)
        self.bytes = defaultdict(int)
        self.errors = defaultdict(int)

    def log(self, proxy: str, response):
        self.requests[proxy] += 1
        self.bytes[proxy] += len(response.content) if response else 0
        if not response or response.status_code >= 400:
            self.errors[proxy] += 1

    def report(self):
        total_bytes = sum(self.bytes.values())
        total_requests = sum(self.requests.values())
        gb = total_bytes / (1024 ** 3)
        print(f"총 요청: {total_requests}, 총 전송: {gb:.2f} GB")
        for proxy, bytes_ in self.bytes.items():
            print(f"  {proxy[:30]}: {bytes_ / 1024:.0f} KB")


metrics = ProxyMetrics()

# 사용
response = requests.get(url, proxies=..., timeout=10)
metrics.log(proxy_url, response)

# 작업 끝나면
metrics.report()
