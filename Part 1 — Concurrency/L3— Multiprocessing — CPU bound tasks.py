# multiprocessing_demo.py
# Use case: image processing, data crunching, ML model inference —
# anything that keeps the CPU busy with actual computation.

import multiprocessing
import time

def cpu_heavy(n):
    """Simulates a CPU-intensive task — pure number crunching."""
    total = 0
    for i in range(n):
        total += i * i          # keep CPU busy
    return total


# ── Sequential (1 core) ───────────────────────────────────────
def sequential():
    start = time.perf_counter()
    cpu_heavy(10_000_000)
    cpu_heavy(10_000_000)
    cpu_heavy(10_000_000)
    cpu_heavy(10_000_000)
    print(f"Sequential: {time.perf_counter() - start:.2f}s")


# ── Multiprocessing (multiple cores) ──────────────────────────
def parallel():
    start = time.perf_counter()

    # Each Process runs in a SEPARATE Python interpreter
    # with its OWN memory space and OWN GIL
    p1 = multiprocessing.Process(target=cpu_heavy, args=(10_000_000,))
    p2 = multiprocessing.Process(target=cpu_heavy, args=(10_000_000,))
    p3 = multiprocessing.Process(target=cpu_heavy, args=(10_000_000,))
    p4 = multiprocessing.Process(target=cpu_heavy, args=(10_000_000,))

    for p in [p1, p2, p3, p4]: p.start()
    for p in [p1, p2, p3, p4]: p.join()

    print(f"Parallel: {time.perf_counter() - start:.2f}s")
    # ~2-4x faster on a 4-core machine


# ── ProcessPoolExecutor — the clean way ───────────────────────
from concurrent.futures import ProcessPoolExecutor

# IMPORTANT: multiprocessing code MUST be under if __name__ == '__main__'
# On Windows, new processes re-import the script — without this guard,
# each new process would spawn MORE processes → infinite loop crash.
if __name__ == '__main__':
    sequential()
    parallel()

    nums = [5_000_000, 8_000_000, 3_000_000, 10_000_000]

    with ProcessPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(cpu_heavy, nums))
        print(results)


# ── Shared memory between processes ───────────────────────────
# Processes don't share memory by default (unlike threads).
# Use multiprocessing.Value or Queue to communicate.

from multiprocessing import Value, Queue

def worker(shared_val):
    with shared_val.get_lock():     # lock for process safety
        shared_val.value += 1

if __name__ == '__main__':
    count = Value('i', 0)           # 'i' = integer type
    procs = [multiprocessing.Process(target=worker, args=(count,)) for _ in range(5)]
    for p in procs: p.start()
    for p in procs: p.join()
    print(f"Shared count: {count.value}")   # 5