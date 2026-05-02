
# ─────────────────────────────────────────────
# LESSON 9 — Functions
# A function is a reusable block of code.
# Define once, call (use) it many times.
# Syntax: def function_name(parameters):
# ─────────────────────────────────────────────

# ── Basic function — no parameters ────────────
def greet():
    # This code runs every time greet() is called
    print("Hello! Welcome to Python.")

greet()    # calling the function


# ── Function with parameters ───────────────────
# Parameters are variables that receive values
def greet_user(name):
    print(f"Hello, {name}!")

greet_user("Rashid")   # 'name' gets value "Rashid"
greet_user("Ali")      # 'name' gets value "Ali"


# ── Function with return value ─────────────────
# 'return' sends a value back to the caller
def add(a, b):
    result = a + b
    return result        # sends the sum back

total = add(10, 25)     # total gets the returned value
print(total)            # 35


# ── Default parameters ─────────────────────────
# If the caller doesn't pass a value, use the default
def power(base, exponent=2):    # exponent defaults to 2
    return base ** exponent

print(power(3))         # 9   → 3² (uses default)
print(power(3, 3))      # 27  → 3³ (overrides default)


# ── Keyword arguments ──────────────────────────
# Pass arguments by name — order doesn't matter
def student_info(name, age, city):
    print(f"{name} | {age} | {city}")

student_info(age=22, city="Delhi", name="Rashid")


# ── *args — accept any number of arguments ─────
# *args collects all extra positional args as a tuple
def add_all(*nums):
    print(f"Received: {nums}")   # it's a tuple
    return sum(nums)

print(add_all(1, 2, 3))         # 6
print(add_all(10, 20, 30, 40))  # 100


# ── **kwargs — accept keyword arguments ────────
# **kwargs collects extra keyword args as a dict
def display_info(**details):
    for key, value in details.items():
        print(f"{key}: {value}")

display_info(name="Rashid", role="Developer", city="Delhi")


# ── Lambda — anonymous one-line functions ──────
# Useful for short, simple operations
square = lambda x: x ** 2
print(square(5))           # 25

# Common use — sorting with a custom key
names = ["Charlie", "Alice", "Bob"]
names.sort(key=lambda n: len(n))  # sort by name length
print(names)    # ['Bob', 'Alice', 'Charlie']


# ── Scope — where variables live ───────────────
total = 100      # global variable (accessible everywhere)

def show_total():
    local_var = 50   # local — only exists inside this function
    print(total)     # can READ global variable

show_total()
# print(local_var)   # ERROR — local_var doesn't exist here


# Tip: Functions follow the DRY principle — Don't Repeat Yourself. Any code you write more than twice should become a function.
