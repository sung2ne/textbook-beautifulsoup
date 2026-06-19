import pandas as pd


def detect_anomaly(metrics_file="metrics.parquet", n_recent=30):
    df = pd.read_parquet(metrics_file)
    df = df.sort_values("started_at")

    if len(df) < n_recent:
        return None  # 데이터 부족

    recent = df.tail(n_recent)
    current = df.iloc[-1]

    avg_rows = recent.head(-1)["rows_extracted"].mean()
    avg_success = recent.head(-1)["success_rate"].mean()

    alerts = []

    if current["rows_extracted"] < avg_rows * 0.5:
        alerts.append(
            f"⚠️ 수집 행 수 급감: {current['rows_extracted']:.0f} (평균 {avg_rows:.0f})"
        )

    if current["success_rate"] < 0.7:
        alerts.append(
            f"⚠️ 성공률 저하: {current['success_rate']:.1%} (평균 {avg_success:.1%})"
        )

    if current["validation_rate"] < 0.9:
        alerts.append(
            f"⚠️ 검증 통과율 저하: {current['validation_rate']:.1%}"
        )

    return alerts


alerts = detect_anomaly()
if alerts:
    for a in alerts:
        print(a)
