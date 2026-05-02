# ─────────────────────────────────────────────
# LESSON 2 — Input, Output & Type Casting
# input() reads what the user types from keyboard.
# print() displays output to the terminal.
# ─────────────────────────────────────────────

# ── Basic output with print() ──────────────────
print("Hello, World!")            # prints a string
print(42)                         # prints a number
print(True)                       # prints a boolean

# ── print() with multiple values ───────────────
# Comma separates values with a space by default
name = "Rashid"
age  = 22
print("Name:", name, "| Age:", age)
# Output: Name: Rashid | Age: 22

# ── f-strings (formatted strings) ─────────────
# The cleanest way to embed variables inside text
# Prefix the string with f, then use {variable}
print(f"Hello, {name}! You are {age} years old.")
# Output: Hello, Rashid! You are 22 years old.

# You can even put expressions inside {}
print(f"In 5 years you will be {age + 5}")

# ── Reading input from the user ────────────────
# input() shows a prompt and waits for the user
# IMPORTANT: input() ALWAYS returns a string!
# user_name = input("Enter your name: ")
# print(f"Welcome, {user_name}!")

# ── Type Casting (converting between types) ────
# Cast string → integer with int()
user_age_str = "25"        # this is a string "25"
user_age_int = int(user_age_str)  # now it's number 25
print(user_age_int + 5)    # Output: 30

# Cast string → float with float()
user_price = "99.5"
price = float(user_price)  # now it's 99.5
print(price * 2)           # Output: 199.0

# Cast number → string with str()
score = 100
message = "Your score is: " + str(score)  # must cast!
print(message)             # Output: Your score is: 100

# Cast to bool — empty/zero is False, rest is True
print(bool(0))             # False
print(bool(1))             # True
print(bool(""))            # False (empty string)
print(bool("hello"))       # True

# ── Real-world pattern (with input + casting) ──
# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))
# print(f"Sum = {num1 + num2}")
# Tip: input() always returns a string. If the user types 25, you get '25', not 25. Always convert (cast) when you need math.