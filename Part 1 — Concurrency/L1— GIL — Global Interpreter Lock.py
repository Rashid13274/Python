# ─────────────────────────────────────────────────────────────
# GIL — Global Interpreter Lock
#
# Python's CPython interpreter has ONE lock around the entire
# interpreter. Only ONE thread executes Python bytecode at a time.
#
# CONSEQUENCE:
#   Threading   → good for I/O-bound tasks (file, network, DB)
#                 while one thread waits on I/O, others can run
#   Threading   → BAD for CPU-bound tasks (heavy math, loops)
#                 threads take turns → no real parallelism
#   Multiprocessing → each process has its OWN interpreter + GIL
#                     TRUE parallelism for CPU-bound tasks
#
# Rule of thumb:
#   Waiting for something?      → Threading or asyncio
#   Crunching numbers/data?     → Multiprocessing
# ─────────────────────────────────────────────────────────────