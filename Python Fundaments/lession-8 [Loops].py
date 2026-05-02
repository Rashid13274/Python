
# ─────────────────────────────────────────────
# LESSON 8 — Loops
# Loops let you repeat code without copy-pasting.
# Python has two types: 'for' and 'while'
# ─────────────────────────────────────────────

# ════════════════════════════════════════════════
# FOR LOOP — iterate over a sequence
# ════════════════════════════════════════════════

# ── Loop over a list ───────────────────────────
fruits = ["apple", "mango", "cherry"]
for fruit in fruits:
    print(fruit)    # prints each fruit one by one

# ── Loop over a string ─────────────────────────
for char in "Hello":
    print(char)     # H, e, l, l, o (one per line)

# ── range() — generate a sequence of numbers ───
# range(stop) → 0 to stop-1
for i in range(5):
    print(i)        # 0 1 2 3 4

# range(start, stop) → start to stop-1
for i in range(1, 6):
    print(i)        # 1 2 3 4 5

# range(start, stop, step) → with a step
for i in range(0, 20, 5):
    print(i)        # 0 5 10 15

# ── enumerate() — get index + value together ───
skills = ["Python", "Django", "FastAPI"]
for index, skill in enumerate(skills):
    print(f"{index + 1}. {skill}")
# Output:
# 1. Python
# 2. Django
# 3. FastAPI

# ── Nested for loop ────────────────────────────
# A loop inside a loop — runs inner loop fully
# for each iteration of the outer loop
for row in range(1, 4):           # rows 1, 2, 3
    for col in range(1, 4):       # cols 1, 2, 3
        print(f"{row}x{col}={row*col}", end="  ")
    print()   # newline after each row


# ════════════════════════════════════════════════
# WHILE LOOP — repeat as long as condition is True
# ════════════════════════════════════════════════

# ── Basic while loop ───────────────────────────
count = 1
while count <= 5:
    print(f"Count: {count}")
    count += 1    # IMPORTANT: increment or it loops forever!

# ── while with user input (simulation) ────────
# password = ""
# while password != "secret":
#     password = input("Enter password: ")
# print("Access granted!")

# ── break — exit the loop immediately ──────────
for num in range(1, 10):
    if num == 5:
        break             # stop the loop when num is 5
    print(num)            # prints 1 2 3 4

# ── continue — skip current iteration ──────────
for num in range(1, 8):
    if num % 2 == 0:
        continue          # skip even numbers
    print(num)            # prints 1 3 5 7

# ── pass — do nothing (placeholder) ────────────
for i in range(5):
    pass                  # empty loop, no error


# ── step — how it works ──────────
# range(start, stop, step)
# start → where loop begins
# stop → stops before this value
# step → how much to move each time

for i in range(0 , 5):
    print(i)
# 0, 1, 2, 3, 4, 5

for i in range(0, 10, 2):
    print(i)
# 0, 2, 4, 6, 8


for i in range(1, 10, 3):
    print(i)
# 1, 4, 7



# Tip: Use 'for' when you know how many times to loop (iterating a list, range). Use 'while' when you loop until a condition changes.
