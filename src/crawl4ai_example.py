import asyncio
from crawl4ai import AsyncWebCrawler


async def crawl_with_crawl4ai(url: str) -> str:
    async with AsyncWebCrawler(verbose=False) as crawler:
        result = await crawler.arun(url=url)
        return result.markdown


async def main():
    markdown = await crawl_with_crawl4ai("https://quotes.toscrape.com")
    print(markdown[:500])


asyncio.run(main())
