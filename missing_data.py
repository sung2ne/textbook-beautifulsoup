import pandas as pd
import numpy as np

df = pd.DataFrame([
    {"name": "A", "price": 1000, "discount": 0.1},
    {"name": "B", "price": 2000, "discount": None},
    {"name": "C", "price": None, "discount": 0.2},
    {"name": "D", "price": 4000, "discount": 0.0},
])

# 결측 현황
print(df.isna().sum())
# name        0
# price       1
# discount    1
