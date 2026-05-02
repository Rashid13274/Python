# ─────────────────────────────────────────────
# LESSON 4 — Operators
# Operators are symbols that perform operations
# on values (called operands).
# ─────────────────────────────────────────────

# ── Arithmetic operators ───────────────────────
a = 15
b = 4

print(a + b)    # 19  → Addition
print(a - b)    # 11  → Subtraction
print(a * b)    # 60  → Multiplication
print(a / b)    # 3.75 → Division (always float)
print(a // b)   # 3   → Floor division (no decimal)
print(a % b)    # 3   → Modulo (remainder after ÷)
print(a ** b)   # 50625 → Exponentiation (15⁴)

# Modulo trick — check if a number is even or odd
num = 17
if num % 2 == 0:
    print("Even")
else:
    print("Odd")   # prints Odd

# ── Comparison operators ───────────────────────
# These always return True or False
x = 10
y = 20

print(x == y)   # False → Equal to
print(x != y)   # True  → Not equal to
print(x > y)    # False → Greater than
print(x < y)    # True  → Less than
print(x >= 10)  # True  → Greater than or equal
print(x <= 9)   # False → Less than or equal

# ── Assignment operators ───────────────────────
score = 100
score += 10     # same as: score = score + 10
score -= 5      # same as: score = score - 5
score *= 2      # same as: score = score * 2
score //= 3     # same as: score = score // 3
print(score)    # 70

# ── Logical operators ──────────────────────────
# Combine multiple conditions
age = 22
has_id = True

# and → both conditions must be True
print(age >= 18 and has_id)    # True

# or → at least one condition must be True
is_weekend = False
print(age >= 18 or is_weekend) # True

# not → flips True to False and vice versa
print(not is_weekend)          # True
print(not has_id)              # False

# ── Identity & Membership operators ────────────
name = "Rashid"

# 'in' checks if value exists inside a sequence
print("R" in name)             # True
print("z" not in name)         # True

# 'is' checks if two variables point to same object
# (different from == which checks value equality)
a = None
print(a is None)               # True  (correct way)

print(a == None)               # True  (works but avoid)

# Tip: The // operator is floor division — it always rounds DOWN to the nearest integer. 7 // 2 gives 3, not 3.5.
