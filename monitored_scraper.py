import time
from pydantic import ValidationError


def run_scraper(job_name, urls):
    metrics = ScrapingMetrics(job_name=job_name)
    metrics.started_at = pd.Timestamp.now()
    start = time.time()

    extracted = []
    metrics.urls_attempted = len(urls)

    for url in urls:
        try:
            items = scrape_one(url)
            extracted.extend(items)
            metrics.urls_succeeded += 1
        except Exception as e:
            metrics.urls_failed += 1
            log_error(url, e)

    metrics.rows_extracted = len(extracted)

    validated = []
    for raw in extracted:
        try:
            validated.append(MyModel(**raw))
        except ValidationError as e:
            log_validation_error(raw, e)

    metrics.rows_validated = len(validated)
    metrics.duration_seconds = time.time() - start

    # 저장
    save_to_db([v.model_dump() for v in validated])

    # 메트릭 기록
    record_metrics(metrics.to_dict())

    # 이상 탐지·알림
    alerts = detect_anomaly()
    if alerts:
        notify(alerts)


run_scraper("quotes_daily", urls)
