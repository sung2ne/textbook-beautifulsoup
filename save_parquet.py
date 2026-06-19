import pandas as pd

df = pd.DataFrame([
    {"name": "BS4", "stars": 13000, "category": "parser"},
    {"name": "requests", "stars": 51000, "category": "http"},
])

df.to_parquet("output.parquet", index=False)

# 읽기
df2 = pd.read_parquet("output.parquet")
print(df2.dtypes)  # 자료형 그대로
