import pandas as pd

# 예: 상품 페이지에서 카테고리별 상품
scraped = [
    {
        "category": "도서",
        "items": [
            {"name": "BeautifulSoup 가이드", "price": 29900},
            {"name": "파이썬 기초", "price": 18000},
        ],
    },
    {
        "category": "음반",
        "items": [
            {"name": "재즈 클래식", "price": 15000},
        ],
    },
]

# 한 줄 한 줄로 평탄화
rows = []
for cat in scraped:
    for item in cat["items"]:
        rows.append({"category": cat["category"], **item})

df = pd.DataFrame(rows)
print(df)
