# ─────────────────────────────────────────────
# LESSON 7 — Conditional Statements
# if / elif / else lets your program make decisions.
# Python uses indentation (4 spaces) for code blocks.
# ─────────────────────────────────────────────

# ── Basic if statement ─────────────────────────
age = 20

if age >= 18:
    # This block runs only if condition is True
    print("You are an adult")

# ── if / else ─────────────────────────────────
temperature = 35

if temperature > 30:
    print("It's hot outside")
else:
    # This block runs only if condition is False
    print("Weather is nice")

# ── if / elif / else ──────────────────────────
# Use 'elif' for multiple conditions (else-if)
score = 72

if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 60:
    grade = "C"    # ← this runs (72 is between 60–74)
elif score >= 40:
    grade = "D"
else:
    grade = "F"    # runs only if ALL above are False

print(f"Grade: {grade}")   # Grade: C

# ── Nested conditions ──────────────────────────
# A condition inside another condition
has_ticket = True
vip = False

if has_ticket:
    if vip:
        print("Welcome to VIP lounge!")
    else:
        print("Welcome! Please find your seat.")
else:
    print("Sorry, you need a ticket to enter.")

# ── Combining conditions with and / or ─────────
username = "admin"
password = "secure123"

if username == "admin" and password == "secure123":
    print("Login successful")
else:
    print("Invalid credentials")

# ── Ternary (one-line if-else) ─────────────────
# Syntax: value_if_true  if  condition  else  value_if_false
num = 10
label = "even" if num % 2 == 0 else "odd"
print(label)   # 'even'

# ── Truthiness — what counts as True/False? ────
# Falsy values: 0, 0.0, "", [], {}, None, False
# Everything else is Truthy

name = ""
if name:                      # empty string is Falsy
    print(f"Hello, {name}")
else:
    print("Name is empty!")   # this runs


# Tip: Python uses indentation (4 spaces) to define blocks — NOT curly braces {}. Indentation IS the syntax. Get it wrong and Python crashes.
