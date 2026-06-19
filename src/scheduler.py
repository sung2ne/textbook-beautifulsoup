import time
import pandas as pd
from pathlib import Path
from src.runner import run_collection


METRICS_FILE = "data/metrics.parquet"


def record_metrics(metrics: dict):
    Path(METRICS_FILE).parent.mkdir(exist_ok=True)
    new_row = pd.DataFrame([metrics])
    if Path(METRICS_FILE).exists():
        existing = pd.read_parquet(METRICS_FILE)
        combined = pd.concat([existing, new_row], ignore_index=True)
    else:
        combined = new_row
    combined.to_parquet(METRICS_FILE, index=False)


def detect_anomaly() -> list[str]:
    if not Path(METRICS_FILE).exists():
        return []
    df = pd.read_parquet(METRICS_FILE)
    if len(df) < 5:
        return []
    recent = df.tail(10)
    current = df.iloc[-1]

    alerts = []
    avg_count = recent.head(-1)["count"].mean()
    if current["count"] < avg_count * 0.5:
        alerts.append(f"수집 행 수 급감: {int(current['count'])} (평균 {avg_count:.0f})")

    return alerts


def send_alert(msg: str):
    """Slack 등으로 알림 (PART 08. Ch 07 참고)."""
    print(f"[ALERT] {msg}")


def job_with_metrics():
    start = time.time()
    try:
        headlines = run_collection()
        metrics = {
            "timestamp": pd.Timestamp.now(),
            "count": len(headlines),
            "duration": time.time() - start,
            "status": "success",
        }
    except Exception as e:
        metrics = {
            "timestamp": pd.Timestamp.now(),
            "count": 0,
            "duration": time.time() - start,
            "status": f"failed: {e}",
        }
        send_alert(f"수집 실패: {e}")

    record_metrics(metrics)

    for alert in detect_anomaly():
        send_alert(alert)


def main():
    scheduler = BlockingScheduler()
    scheduler.add_job(
        job_with_metrics,
        "cron",
        hour="*",
        minute=0,
        max_instances=1,
        coalesce=True,
    )
    scheduler.add_job(job_with_metrics, "date")
    scheduler.start()


if __name__ == "__main__":
    main()
