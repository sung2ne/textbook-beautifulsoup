import requests
import time


def fetch_with_backoff(url, max_retries=5, base_delay=1.0):
    for attempt in range(max_retries):
        try:
            response = requests.get(url, timeout=10)
            if response.status_code in (429, 503):
                retry_after = response.headers.get("Retry-After")
                if retry_after:
                    delay = float(retry_after)
                else:
                    delay = base_delay * (2 ** attempt)
                print(f"{response.status_code}: {delay:.1f}초 대기")
                time.sleep(delay)
                continue

            response.raise_for_status()
            return response

        except requests.ConnectionError as e:
            delay = base_delay * (2 ** attempt)
            print(f"연결 실패: {delay:.1f}초 대기")
            time.sleep(delay)

    raise Exception(f"{max_retries}회 시도 실패: {url}")


# 사용
response = fetch_with_backoff("https://example.com")
