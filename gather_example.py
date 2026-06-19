import asyncio
import time


async def fetch(name, delay):
    print(f"{name} 시작")
    await asyncio.sleep(delay)
    print(f"{name} 끝")
    return name


async def main():
    start = time.time()
    results = await asyncio.gather(
        fetch("A", 1),
        fetch("B", 2),
        fetch("C", 3),
    )
    print(f"결과: {results}, 시간: {time.time() - start:.1f}초")


asyncio.run(main())
