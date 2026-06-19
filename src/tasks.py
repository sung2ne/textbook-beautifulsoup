import time
from src.metrics import scrape_requests_total, scrape_duration


@app.task
def scrape_page(url):
    source = urlparse(url).netloc
    start = time.time()

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        scrape_requests_total.labels(source=source, status="success").inc()
        return response.text
    except Exception:
        scrape_requests_total.labels(source=source, status="failure").inc()
        raise
    finally:
        scrape_duration.labels(source=source).observe(time.time() - start)
