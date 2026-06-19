import random
import requests


class ProxyPool:
    def __init__(self, proxies: list[str]):
        self.proxies = proxies
        self.dead = set()

    def get_random(self) -> str | None:
        available = [p for p in self.proxies if p not in self.dead]
        if not available:
            return None
        return random.choice(available)

    def mark_dead(self, proxy: str):
        self.dead.add(proxy)
        print(f"프록시 사망: {proxy[:30]}... (남은 활성: {len(self.proxies) - len(self.dead)})")


pool = ProxyPool([
    "http://user:pass@proxy1.example.com:8080",
    "http://user:pass@proxy2.example.com:8080",
    "http://user:pass@proxy3.example.com:8080",
])


def fetch_with_proxy(url):
    for attempt in range(3):
        proxy_url = pool.get_random()
        if not proxy_url:
            raise Exception("모든 프록시가 사망")

        try:
            response = requests.get(
                url,
                proxies={"http": proxy_url, "https": proxy_url},
                timeout=10,
            )
            if response.status_code == 200:
                return response
            elif response.status_code in (403, 429):
                pool.mark_dead(proxy_url)
        except requests.RequestException:
            pool.mark_dead(proxy_url)

    raise Exception("재시도 모두 실패")
