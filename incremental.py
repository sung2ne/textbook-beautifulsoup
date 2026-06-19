import pandas as pd

# 첫 청크
df = pd.DataFrame(scrape_chunk(1))
df.to_parquet("data.parquet", index=False)

# 이후 청크
for chunk_num in range(2, 100):
    chunk = pd.DataFrame(scrape_chunk(chunk_num))
    # parquet은 append 직접 불가 — 추가 처리 필요
    existing = pd.read_parquet("data.parquet")
    combined = pd.concat([existing, chunk], ignore_index=True)
    combined.to_parquet("data.parquet", index=False)
