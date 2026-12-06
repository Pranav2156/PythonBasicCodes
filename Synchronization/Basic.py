import asyncio


async def task1():
    print("Task1 started")
    await asyncio.sleep(5)
    print("Task1 Finished")


async def task2():
    print("Task2 started")
    await asyncio.sleep(4)
    print("Task2 Finished")


async def task3():
    print("Task3 started")
    await asyncio.sleep(3)
    print("Task3 Finished")


async def task4():
    print("Task4 started")
    await asyncio.sleep(2)
    print("Task4 Finished")

async def main():
    await asyncio.gather(task1(),task2(),task3(),task4())

asyncio.run(main())
