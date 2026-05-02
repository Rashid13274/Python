# ─────────────────────────────────────────────
# INTERMEDIATE L4 — File Handling
# 'r'=read  'w'=write(overwrite)  'a'=append
# Always use 'with open(...)' — auto-closes safely
# ─────────────────────────────────────────────

import os, json, csv

# ── Text files ────────────────────────────────
with open("students.txt", "w") as f:
    f.write("Rashid,22,Delhi\n")
    f.write("Ali,20,Mumbai\n")

with open("students.txt", "a") as f:   # append without overwriting
    f.write("Sara,21,Chennai\n")

# Read line by line (memory-efficient)
with open("students.txt", "r") as f:
    for line in f:
        name, age, city = line.strip().split(",")
        print(f"{name} | {age} | {city}")

# ── JSON files (most common in web projects) ──
user = {"id": 1, "name": "Rashid", "skills": ["Python"], "active": True}

with open("user.json", "w") as f:
    json.dump(user, f, indent=4)   # dict → JSON file

with open("user.json") as f:
    data = json.load(f)            # JSON file → dict

print(data["name"])     # Rashid
print(type(data))       # <class 'dict'>

# Convert dict ↔ JSON string (for API work)
json_str = json.dumps(user)         # dict → string
back     = json.loads(json_str)     # string → dict

# ── CSV files ─────────────────────────────────
rows = [["Name","Age","City"],["Rashid",22,"Delhi"],["Ali",20,"Mumbai"]]

with open("data.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)

with open("data.csv") as f:
    for row in csv.DictReader(f):   # each row as dict
        print(f"{row['Name']} from {row['City']}")

# ── OS utilities ──────────────────────────────
print(os.path.exists("user.json"))             # True
os.makedirs("output", exist_ok=True)           # safe mkdir
path = os.path.join("output", "result.txt")   # cross-platform path