from sqlalchemy import create_engine
import pandas as pd

# postgresql://user:pass@host:port/dbname
DATABASE_URL = "postgresql+psycopg://scraper:secret@localhost:5432/scraping"
engine = create_engine(DATABASE_URL)

df.to_sql("quotes", engine, if_exists="append", index=False)
