import asyncio
import time

async def task(name):
    print(f"Task {name} started")
    await asyncio.sleep(2)
    print(f"Task {name} finished")

async def run_async():
    tasks = []
    start = time.time()

    for i in range(5):
        tasks.append(task(i))

    await asyncio.gather(*tasks)

    end = time.time()
    print("Asyncio time:", end - start)

def run_sequential():
    start = time.time()
    for i in range(5):
        time.sleep(2)
    end = time.time()
    print("Sequential time:", end - start)

if __name__ == "__main__":
    print("=== Sequential ===")
    run_sequential()

    print("\n=== Asyncio ===")
    asyncio.run(run_async())