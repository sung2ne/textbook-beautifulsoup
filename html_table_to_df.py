import pandas as pd

# 페이지의 모든 표를 DataFrame 리스트로
url = "https://en.wikipedia.org/wiki/List_of_largest_cities"
tables = pd.read_html(url)
print(f"표 {len(tables)}개 발견")

# 첫 번째 표
df = tables[0]
print(df.head())
