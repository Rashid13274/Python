# ─────────────────────────────────────────────
# LESSON 10 — List Comprehensions
# A short, elegant way to create a new list
# from an existing one — all in one line.
# Syntax: [expression  for item in iterable]
# ─────────────────────────────────────────────

# ── Problem: square numbers from 1 to 10 ──────

# Old way (for loop — 4 lines)
squares_old = []
for n in range(1, 11):
    squares_old.append(n ** 2)
print(squares_old)
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# NEW way — list comprehension (1 line!)
squares = [n ** 2 for n in range(1, 11)]
print(squares)
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# Result is exactly the same — just much shorter!


# ── With a condition (filter) ──────────────────
# Syntax: [expression  for item in iterable  if condition]

# Get only even numbers from 1 to 20
evens = [n for n in range(1, 21) if n % 2 == 0]
print(evens)    # [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

# Get words longer than 4 characters
words = ["python", "is", "fun", "and", "powerful"]
long_words = [w for w in words if len(w) > 4]
print(long_words)    # ['python', 'powerful']


# ── Transform + filter together ────────────────
# Square only odd numbers from 1 to 10
odd_squares = [n**2 for n in range(1, 11) if n % 2 != 0]
print(odd_squares)   # [1, 9, 25, 49, 81]


# ── Transforming strings ────────────────────────
names = ["rashid", "ali", "sara", "mike"]

# Capitalise every name
titled = [name.capitalize() for name in names]
print(titled)        # ['Rashid', 'Ali', 'Sara', 'Mike']

# Get lengths of each name
lengths = [len(name) for name in names]
print(lengths)       # [6, 3, 4, 4]


# ── Working with dictionaries ──────────────────
prices = {"apple": 30, "mango": 80, "grape": 120}

# Get only items under ₹100
affordable = {k: v for k, v in prices.items() if v < 100}
print(affordable)    # {'apple': 30, 'mango': 80}
# Note: use {} for dict comprehension, [] for list


# ── Nested list comprehension ──────────────────
# Flatten a 2D list (list of lists) into 1D
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print(flat)    # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# ── When NOT to use comprehensions ────────────
# If it becomes hard to read — use a regular loop.
# Simple rule: if it fits one clean line → use it.
# If you need multiple conditions + logic → loop.


# Tip: List comprehensions are a Python superpower. They replace 3–5 lines of loop code with one clean, readable line. Learn this well.
