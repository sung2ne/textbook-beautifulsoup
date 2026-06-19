import pandas as pd

df = pd.DataFrame([
    {"url": "/p/1", "title": "A"},
    {"url": "/p/2", "title": "B"},
    {"url": "/p/1", "title": "A (재수집)"},
    {"url": "/p/3", "title": "C"},
])

# 완전 중복 (모든 열 일치) — 보통 거의 없음
df.drop_duplicates()

# 특정 키로 중복
df.drop_duplicates(subset=["url"])

# 어느 쪽을 남길지
df.drop_duplicates(subset=["url"], keep="first")  # 처음 것
df.drop_duplicates(subset=["url"], keep="last")   # 마지막 것 (최신 정보 우선)
df.drop_duplicates(subset=["url"], keep=False)    # 중복은 모두 제거

# 중복 행 확인
print(df[df.duplicated(subset=["url"], keep=False)])
