# aiohttp_demo.py
# aiohttp is the async version of the 'requests' library.
# Install: pip install aiohttp
#
# Why use aiohttp instead of requests?
# 'requests' is BLOCKING — your whole program pauses during each HTTP call.
# aiohttp is NON-BLOCKING — you can send 100 requests and handle them
# as they complete, without waiting for each one in sequence.

import asyncio
import aiohttp
import time


# ── Fetch a single URL ────────────────────────────────────────
async def fetch(session: aiohttp.ClientSession, url: str) -> str:
    """
    session = reusable connection pool (like requests.Session)
    async with = async context manager (closes connection automatically)
    await response.text() = non-blocking read of response body
    """
    async with session.get(url) as response:
        # response.status = HTTP status code (200, 404, etc.)
        data = await response.json()    # or response.text() for HTML
        return data


# ── Sequential vs concurrent fetching ─────────────────────────
URLS = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3",
    "https://jsonplaceholder.typicode.com/posts/4",
    "https://jsonplaceholder.typicode.com/posts/5",
]

async def fetch_all_concurrent():
    start = time.perf_counter()

    # ClientSession manages connection pooling + keep-alive
    # Create ONE session and reuse it for all requests
    async with aiohttp.ClientSession() as session:
        # gather() fires ALL requests simultaneously
        tasks = [fetch(session, url) for url in URLS]
        results = await asyncio.gather(*tasks)

    elapsed = time.perf_counter() - start
    print(f"Fetched {len(results)} URLs in {elapsed:.2f}s")
    for r in results:
        print(f"  Post ID {r['id']}: {r['title'][:40]}...")

asyncio.run(fetch_all_concurrent())


# ── POST request with aiohttp ──────────────────────────────────
async def create_post():
    payload = {"title": "My Post", "body": "Hello world", "userId": 1}

    async with aiohttp.ClientSession() as session:
        async with session.post(
            "https://jsonplaceholder.typicode.com/posts",
            json=payload,           # auto-sets Content-Type: application/json
        ) as response:
            result = await response.json()
            print(f"Created post ID: {result['id']}")
            print(f"Status: {response.status}")   # 201 Created


asyncio.run(create_post())


# ── Error handling ─────────────────────────────────────────────
async def safe_fetch(session: aiohttp.ClientSession, url: str) -> dict | None:
    try:
        async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as resp:
            if resp.status == 200:
                return await resp.json()
            else:
                print(f"HTTP {resp.status} for {url}")
                return None
    except aiohttp.ClientConnectionError:
        print(f"Connection failed: {url}")
        return None
    except asyncio.TimeoutError:
        print(f"Timeout: {url}")
        return None


# ── aiohttp vs requests — when to use which ───────────────────
# requests  → simple scripts, one-off fetches, sync code (FastAPI won't work)
# aiohttp   → async apps, FastAPI backends, high-volume scrapers
#             anywhere you use 'await' and 'async def'