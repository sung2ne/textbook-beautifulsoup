import requests

def safe_get(url, **kwargs):
    try:
        response = requests.get(url, timeout=10, **kwargs)
        response.raise_for_status()
        return response
    except requests.HTTPError as e:
        print(f"HTTP 에러 {e.response.status_code}: {url}")
    except requests.ConnectionError:
        print(f"연결 실패: {url}")
    except requests.Timeout:
        print(f"타임아웃: {url}")
    except requests.RequestException as e:
        print(f"기타 요청 에러: {e}")
    return None
