from celery.exceptions import MaxRetriesExceededError


@app.task(bind=True)
def scrape_page(self, url):
    try:
        # ... 스크래핑 ...
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except (requests.ConnectionError, requests.Timeout) as exc:
        try:
            raise self.retry(exc=exc, max_retries=5, countdown=2 ** self.request.retries)
        except MaxRetriesExceededError:
            # DLQ로 보냄
            dead_letter.apply_async(args=[url, str(exc)], queue="dlq")
            return None


@app.task(queue="dlq")
def dead_letter(url: str, error: str):
    """영구 실패 작업 기록."""
    import logging
    logger = logging.getLogger("dlq")
    logger.error(f"DLQ entry: {url} — {error}")

    # DB에 영구 기록
    save_to_dlq_table(url, error)
