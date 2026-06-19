import sqlite3
import pandas as pd

df = pd.DataFrame([
    {"name": "BS4", "stars": 13000},
    {"name": "requests", "stars": 51000},
])

# pandas → SQLite
conn = sqlite3.connect("scraping.db")
df.to_sql("libraries", conn, if_exists="replace", index=False)

# 읽기
df2 = pd.read_sql("SELECT * FROM libraries WHERE stars > 20000", conn)
print(df2)
conn.close()
