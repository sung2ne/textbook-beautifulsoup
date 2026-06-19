import requests
import time
from tenacity import retry, stop_after_attempt, wait_random_exponential


class RetryableHTTPError(Exception):
    def __init__(self, response):
        self.response = response



@retry(
    stop=stop_after_attempt(5),
    wait=wait_random_exponential(multiplier=2, max=60),
    retry=lambda retry_state: isinstance(retry_state.outcome.exception(), RetryableHTTPError),
)

def fetch(url):
    response = requests.get(url, timeout=10)

    if response.status_code in (429, 503):
        retry_after = response.headers.get("Retry-After")
        if retry_after:
            time.sleep(float(retry_after))
        raise RetryableHTTPError(response)

    response.raise_for_status()
    return response
