import asyncio


async def hello():
    print("안녕")
    await asyncio.sleep(1)
    print("끝")


# coroutine 실행
asyncio.run(hello())
