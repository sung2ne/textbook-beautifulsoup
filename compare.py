import asyncio
import time
import requests
from crawl4ai import AsyncWebCrawler
from src.html_to_md import html_to_markdown


URL = "https://quotes.toscrape.com"


# 1. 수동
start = time.time()
html = requests.get(URL).text
md_manual = html_to_markdown(html)
print(f"수동: {time.time() - start:.2f}초, {len(md_manual)}자")


# 2. Crawl4AI
async def crawl_test():
    start = time.time()
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url=URL)
    print(f"Crawl4AI: {time.time() - start:.2f}초, {len(result.markdown)}자")


asyncio.run(crawl_test())
