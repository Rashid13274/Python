# ─────────────────────────────────────────────
# INTERMEDIATE L8 — Generators & Functional Tools
# Generator = lazy function that yields one value at a time
# 1M items list = ~8MB RAM
# 1M items generator = ~120 bytes (only one exists at a time)
# ─────────────────────────────────────────────

# ── Generator with yield ───────────────────────
def count_up(start, stop):
    n = start
    while n <= stop:
        yield n       # pause here, send value, resume next call
        n += 1

gen = count_up(1, 5)
print(next(gen))    # 1
print(next(gen))    # 2

for num in count_up(1, 5):
    print(num)      # 1 2 3 4 5

# ── Real-world: read huge file without loading all ─
def read_lines(filepath):
    with open(filepath) as f:
        for line in f:
            yield line.strip()   # one line in RAM at a time

# for line in read_lines("biglog.txt"):
#     process(line)

# ── Generator expression — inline lazy sequence ─
sq_gen  = (x**2 for x in range(10))   # lazy, () not []
sq_list = [x**2 for x in range(10)]   # eager, [] loads all

print(sum(x**2 for x in range(10)))   # 285 — memory efficient


# ── map() — transform every item ──────────────
numbers  = [1, 2, 3, 4, 5]
squared  = list(map(lambda x: x**2, numbers))
print(squared)      # [1, 4, 9, 16, 25]

str_nums = ["10", "20", "30"]
int_nums = list(map(int, str_nums))    # int() on each
print(int_nums)     # [10, 20, 30]

names = ["rashid", "ali", "sara"]
upper = list(map(str.upper, names))
print(upper)        # ['RASHID', 'ALI', 'SARA']


# ── filter() — keep items that pass a test ────
scores = [85, 42, 91, 55, 73, 38, 96]

passing = list(filter(lambda s: s >= 60, scores))
print(passing)      # [85, 91, 73, 96]

# Remove all falsy values (None, "", 0, [])
data  = ["Rashid", "", "Ali", None, "Sara"]
clean = list(filter(None, data))
print(clean)        # ['Rashid', 'Ali', 'Sara']

# ── Modern preference: comprehensions ─────────
# These are equivalent but comprehensions are more readable:
squared2  = [x**2 for x in numbers]
passing2  = [s for s in scores if s >= 60]