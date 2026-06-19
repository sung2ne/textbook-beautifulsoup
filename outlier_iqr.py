import pandas as pd

def remove_outliers_iqr(df, column, factor=1.5):
    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - factor * iqr
    upper = q3 + factor * iqr
    return df[(df[column] >= lower) & (df[column] <= upper)]


df_clean = remove_outliers_iqr(df, "price")
print(f"제거 전: {len(df)}, 제거 후: {len(df_clean)}")
