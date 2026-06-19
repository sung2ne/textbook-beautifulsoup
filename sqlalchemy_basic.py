from sqlalchemy import create_engine
import pandas as pd

# SQLite 엔진
engine = create_engine("sqlite:///scraping.db")

# pandas로 저장
df.to_sql("quotes", engine, if_exists="append", index=False)

# 읽기
df2 = pd.read_sql("SELECT * FROM quotes", engine)
