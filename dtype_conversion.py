import pandas as pd

df = pd.DataFrame([
    {"name": "상품 A", "price_text": "29,900원", "stock_text": "5", "date_text": "2026-05-23"},
    {"name": "상품 B", "price_text": "49,000원", "stock_text": "0", "date_text": "2026-05-22"},
])

# 가격 — 숫자만 추출
df["price"] = df["price_text"].str.replace(r"[^\d]", "", regex=True).astype(int)

# 재고 — int
df["stock"] = df["stock_text"].astype(int)

# 날짜 — datetime
df["date"] = pd.to_datetime(df["date_text"])

# 불필요한 원본 텍스트 제거
df = df.drop(columns=["price_text", "stock_text", "date_text"])

print(df.dtypes)
print(df)
