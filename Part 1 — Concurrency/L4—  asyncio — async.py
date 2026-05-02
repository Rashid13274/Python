# asyncio_demo.py
# asyncio is single-threaded but concurrent via an event loop.
# One thread, but can handle THOUSANDS of I/O operations at once
# by switching tasks whenever one awaits (pauses) on I/O.
#
# KEY CONCEPT:
#   await  = "pause this coroutine, let others run, resume when done"
#   async def = declares a coroutine (a pausable function)
#   event loop = the scheduler that runs all coroutines

import asyncio
import time

# ── Basic coroutine ───────────────────────────────────────────
# 'async def' creates a coroutine — it doesn't run until awaited
async def greet(name: str, delay: float):
    print(f"Hello, {name}!")
    await asyncio.sleep(delay)   # non-blocking sleep — yields control
    print(f"Goodbye, {name}!")


# ── Running a single coroutine ─────────────────────────────────
asyncio.run(greet("Rashid", 1))   # asyncio.run() = start the event loop


# ── Running multiple coroutines CONCURRENTLY ──────────────────
async def main_concurrent():
    start = time.perf_counter()

    # asyncio.gather() runs all coroutines concurrently
    # They all start immediately, event loop switches between them
    await asyncio.gather(
        greet("Rashid", 2),
        greet("Ali",    2),
        greet("Sara",   2),
    )

    print(f"Concurrent: {time.perf_counter() - start:.2f}s")
    # ~2 seconds (not 6!) — all three ran at the same time


asyncio.run(main_concurrent())


# ── Simulating real async work (API/DB calls) ─────────────────
async def fetch_user(user_id: int) -> dict:
    """Simulates a DB/API call that takes time."""
    print(f"Fetching user {user_id}...")
    await asyncio.sleep(1)      # simulate network delay
    return {"id": user_id, "name": f"User{user_id}"}

async def fetch_posts(user_id: int) -> list:
    print(f"Fetching posts for user {user_id}...")
    await asyncio.sleep(1.5)    # simulate slower query
    return [f"post_{i}" for i in range(3)]


async def load_profile(user_id: int):
    # Run both fetches AT THE SAME TIME (not one after the other)
    user, posts = await asyncio.gather(
        fetch_user(user_id),
        fetch_posts(user_id),
    )
    print(f"Loaded: {user['name']} | Posts: {posts}")

asyncio.run(load_profile(42))   # ~1.5s instead of 2.5s


# ── asyncio.create_task() — fire and don't wait immediately ───
async def background_job(name: str):
    await asyncio.sleep(2)
    print(f"Background job '{name}' done!")

async def main_tasks():
    # create_task() schedules the coroutine but doesn't await it yet
    task1 = asyncio.create_task(background_job("cleanup"))
    task2 = asyncio.create_task(background_job("report"))

    print("Tasks created, doing other work...")
    await asyncio.sleep(1)       # do something else while tasks run

    # Now wait for both tasks to finish
    await task1
    await task2
    print("All tasks complete.")

asyncio.run(main_tasks())


# ── async for / async with (advanced) ─────────────────────────
class AsyncCounter:
    """Async iterator — yields values asynchronously."""
    def __init__(self, stop):
        self.current = 0
        self.stop = stop

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.current >= self.stop:
            raise StopAsyncIteration
        await asyncio.sleep(0.1)    # simulate async fetch per item
        val = self.current
        self.current += 1
        return val

async def use_async_iter():
    async for num in AsyncCounter(5):
        print(f"Got: {num}")        # 0, 1, 2, 3, 4

asyncio.run(use_async_iter())