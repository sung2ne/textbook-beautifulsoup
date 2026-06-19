import pandas as pd

df = pd.DataFrame([
    {"name": "BS4", "stars": 13000, "category": "parser"},
    {"name": "requests", "stars": 51000, "category": "http"},
])

df.to_csv("output.csv", index=False, encoding="utf-8-sig")
