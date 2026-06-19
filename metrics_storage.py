import pandas as pd
from pathlib import Path


METRICS_FILE = "metrics.parquet"


def record_metrics(metrics_dict):
    new_row = pd.DataFrame([metrics_dict])

    if Path(METRICS_FILE).exists():
        existing = pd.read_parquet(METRICS_FILE)
        combined = pd.concat([existing, new_row], ignore_index=True)
    else:
        combined = new_row

    combined.to_parquet(METRICS_FILE, index=False)


# 실행
record_metrics(metrics.to_dict())
