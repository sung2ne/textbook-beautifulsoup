import asyncio


async def task(name, semaphore):
    async with semaphore:
        print(f"{name} 시작")
        await asyncio.sleep(2)
        print(f"{name} 끝")


async def main():
    semaphore = asyncio.Semaphore(3)  # 최대 3개 동시
    await asyncio.gather(*[task(f"T{i}", semaphore) for i in range(10)])


asyncio.run(main())
