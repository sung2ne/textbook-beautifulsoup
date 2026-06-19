import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker


engine = create_async_engine("postgresql+asyncpg://scraper:secret@localhost/scraping")
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def save_quote(quote_data):
    async with AsyncSessionLocal() as session:
        async with session.begin():
            session.add(Quote(**quote_data))


async def main():
    tasks = [save_quote(q) for q in scraped_quotes]
    await asyncio.gather(*tasks)
