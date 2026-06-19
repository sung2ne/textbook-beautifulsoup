from sqlalchemy import Column, Integer, String, Text, DateTime, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

Base = declarative_base()


class Quote(Base):
    __tablename__ = "quotes"

    id = Column(Integer, primary_key=True)
    text = Column(Text, nullable=False)
    author = Column(String(100))
    source_url = Column(String(500))
    scraped_at = Column(DateTime, default=datetime.utcnow)


engine = create_engine("sqlite:///scraping.db")
Base.metadata.create_all(engine)  # 테이블 생성

Session = sessionmaker(bind=engine)
session = Session()

# 삽입
new_quote = Quote(text="명언", author="작가", source_url="https://...")
session.add(new_quote)
session.commit()

# 조회
quotes = session.query(Quote).filter(Quote.author == "작가").all()
for q in quotes:
    print(q.text)
