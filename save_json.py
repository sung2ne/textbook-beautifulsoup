import pandas as pd

df = pd.DataFrame([
    {"name": "BS4", "stars": 13000, "tags": ["parser", "python"]},
    {"name": "requests", "stars": 51000, "tags": ["http"]},
])

# 가장 권장 형식 — records
df.to_json("output.json", orient="records", force_ascii=False, indent=2)
