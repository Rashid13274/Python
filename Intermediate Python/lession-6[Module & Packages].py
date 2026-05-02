# ─────────────────────────────────────────────
# INTERMEDIATE L6 — Modules & Packages
# A module = any .py file
# A package = folder of modules
# Standard library = built-in, no install needed
# ─────────────────────────────────────────────

import os, sys, math, random
from datetime import datetime, date, timedelta

# os — filesystem & environment ────────────────
print(os.getcwd())                   # current folder
print(os.path.join("folder","f.txt"))# safe path
print(os.path.exists("user.json"))   # True/False
os.makedirs("logs", exist_ok=True)   # safe mkdir

# math ─────────────────────────────────────────
print(math.sqrt(144))    # 12.0
print(math.floor(9.9))   # 9
print(math.ceil(9.1))    # 10
print(math.pi)           # 3.14159...

# random ───────────────────────────────────────
print(random.randint(1, 100))
print(random.choice(["A", "B", "C"]))
nums = [1, 2, 3, 4, 5]
random.shuffle(nums)
print(nums)

# datetime ─────────────────────────────────────
now   = datetime.now()
today = date.today()
print(now.strftime("%d %b %Y %H:%M"))
print((today - date(2002, 5, 15)).days)  # days since DOB
print(today + timedelta(days=7))         # next week

# ── Import styles ──────────────────────────────
from math import sqrt, pi              # specific import
from os.path import exists, join       # specific functions
import random as rnd                   # alias

# ── Creating your own module ──────────────────
# utils.py:
# ─────────────────────────────────────────────
# def greet(name):
#     return f"Hello, {name}!"
#
# def is_palindrome(s):
#     return s == s[::-1]
# ─────────────────────────────────────────────
# In main.py:
# import utils
# print(utils.greet("Rashid"))

# ── Essential pattern for every Python file ───
# if __name__ == "__main__":
#     # Only runs when file is executed directly
#     # NOT when imported as a module
#     print("Running directly")

# ── pip (run in terminal, NOT Python) ─────────
# pip install requests              install package
# pip freeze > requirements.txt     save dependencies
# pip install -r requirements.txt   install from file
# python -m venv venv               create virtual env