import hashlib
import os
import requests


def cached_get(url, cache_dir="cache"):
    os.makedirs(cache_dir, exist_ok=True)
    key = hashlib.md5(url.encode()).hexdigest()
    cache_file = os.path.join(cache_dir, f"{key}.html")

    if os.path.exists(cache_file):
        with open(cache_file, encoding="utf-8") as f:
            return f.read()

    response = requests.get(url)
    response.raise_for_status()
    with open(cache_file, "w", encoding="utf-8") as f:
        f.write(response.text)
    return response.text


# 같은 URL을 두 번 호출해도 두 번째는 캐시
html1 = cached_get("https://quotes.toscrape.com")
html2 = cached_get("https://quotes.toscrape.com")  # 캐시 사용
