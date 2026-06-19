from prometheus_client import Counter, Gauge, Histogram, start_http_server


# 메트릭 정의
scrape_requests_total = Counter(
    "scrape_requests_total",
    "총 스크래핑 요청 수",
    labelnames=["source", "status"],
)

scrape_duration = Histogram(
    "scrape_duration_seconds",
    "스크래핑 작업 소요 시간",
    labelnames=["source"],
    buckets=[0.1, 0.5, 1.0, 2.0, 5.0, 10.0, 30.0],
)

queue_length = Gauge(
    "celery_queue_length",
    "Celery 큐 대기 작업 수",
    labelnames=["queue_name"],
)


def start_metrics_server(port: int = 9090):
    """별도 포트로 메트릭 endpoint 노출."""
    start_http_server(port)
