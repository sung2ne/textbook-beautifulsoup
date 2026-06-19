import requests
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type


@retry(
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=1, min=2, max=60),
    retry=retry_if_exception_type(requests.HTTPError),
)
def fetch(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response


response = fetch("https://example.com")
