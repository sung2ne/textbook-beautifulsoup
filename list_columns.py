import pandas as pd

df = pd.DataFrame([
    {"name": "Q1", "tags": ["change", "courage"]},
    {"name": "Q2", "tags": ["fear", "courage"]},
    {"name": "Q3", "tags": ["love"]},
])

# 1. explode — 각 태그를 별도 행으로
exploded = df.explode("tags")
print(exploded)

# 2. 문자열로 join
df["tags_str"] = df["tags"].apply(lambda lst: ",".join(lst))

# 3. 원-핫 인코딩 (분석용)
from collections import Counter
all_tags = sorted({t for tags in df["tags"] for t in tags})
for tag in all_tags:
    df[f"tag_{tag}"] = df["tags"].apply(lambda lst: int(tag in lst))
