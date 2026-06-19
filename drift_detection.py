import pandas as pd
from scipy.stats import ks_2samp


def detect_drift(old_df, new_df, column, threshold=0.05):
    """두 분포의 차이를 KS test로 검사."""
    stat, p_value = ks_2samp(old_df[column], new_df[column])
    drifted = p_value < threshold
    return {
        "column": column,
        "ks_statistic": stat,
        "p_value": p_value,
        "drifted": drifted,
    }


# 어제 데이터 vs 오늘 데이터
old = pd.read_parquet("data/2026-05-22.parquet")
new = pd.read_parquet("data/2026-05-23.parquet")

drift = detect_drift(old, new, "price")
if drift["drifted"]:
    send_slack(f"가격 분포가 어제와 크게 다름: p={drift['p_value']:.4f}")
