# ─────────────────────────────────────────────
# LESSON 1 — Variables & Data Types
# A variable is a named box that stores a value.
# In Python, you create a variable simply by
# assigning a value — no 'var' or 'let' needed.
# ─────────────────────────────────────────────

# ── Integer (int) ──────────────────────────────
# Whole numbers, positive or negative, no decimal
age = 22
year = 2024
negative_num = -50

# ── Float ──────────────────────────────────────
# Numbers with a decimal point
price = 99.99
temperature = 36.6
pi = 3.14159

# ── String (str) ───────────────────────────────
# Text enclosed in single or double quotes
name = "Rashid"
city = 'Madhubani'
empty = ""               # an empty string is valid

# ── Boolean (bool) ─────────────────────────────
# Only two values: True or False (capital letter!)
is_logged_in = True
has_premium = False

# ── NoneType ───────────────────────────────────
# Represents "nothing" or "no value yet"
# Like null in JavaScript
result = None

# ── Checking the type of any variable ──────────
# type() tells you what kind of data is stored
print(type(age))          #  'int'
print(type(price))        #  'float'
print(type(name))         #  'str'
print(type(is_logged_in)) #  'bool'
print(type(result))       #  'NoneType'

# ── Multiple assignment (shorthand) ────────────
# Assign multiple variables on one line
x, y, z = 10, 20, 30

# Assign the same value to multiple variables
a = b = c = 0

# ── Naming rules ───────────────────────────────
# Use snake_case (words_with_underscores)
student_name = "Ali"      # correct Python style
# studentName = "Ali"     # camelCase works but avoid
# 2name = "Ali"           # ERROR — can't start with number
