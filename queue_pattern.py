import asyncio
import httpx
from bs4 import BeautifulSoup


async def worker(name, queue, results, client):
    while True:
        url = await queue.get()
        try:
            response = await client.get(url, timeout=10)
            soup = BeautifulSoup(response.text, "lxml")
            quotes = [q.select_one("span.text").get_text(strip=True)
                      for q in soup.select("div.quote")]
            results.extend(quotes)
            print(f"[{name}] {url}: {len(quotes)}개")
        except Exception as e:
            print(f"[{name}] 실패 {url}: {e}")
        finally:
            queue.task_done()


async def main():
    urls = [f"https://quotes.toscrape.com/page/{i}/" for i in range(1, 11)]
    queue = asyncio.Queue()
    results = []

    # URL을 큐에 넣기
    for url in urls:
        await queue.put(url)

    async with httpx.AsyncClient() as client:
        # 워커 시작
        workers = [
            asyncio.create_task(worker(f"W{i}", queue, results, client))
            for i in range(3)
        ]

        # 모든 작업 끝날 때까지
        await queue.join()

        # 워커 종료
        for w in workers:
            w.cancel()

    print(f"총 {len(results)}개")


asyncio.run(main())
