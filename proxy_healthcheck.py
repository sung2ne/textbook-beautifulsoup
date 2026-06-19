import requests


def is_proxy_alive(proxy_url: str, timeout: float = 5.0) -> bool:
    try:
        response = requests.get(
            "https://httpbin.org/ip",
            proxies={"https": proxy_url},
            timeout=timeout,
        )
        return response.status_code == 200
    except requests.RequestException:
        return False


# 전체 풀 헬스 체크
def healthcheck_pool(pool: ProxyPool):
    alive = []
    for proxy in pool.proxies:
        if is_proxy_alive(proxy):
            alive.append(proxy)
        else:
            pool.dead.add(proxy)
    print(f"활성 프록시: {len(alive)}/{len(pool.proxies)}")
    return alive
