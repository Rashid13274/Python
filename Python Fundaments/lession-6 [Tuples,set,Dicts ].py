# Tuples, Sets & Dicts
# ─────────────────────────────────────────────
# LESSON 6 — Tuples, Sets & Dictionaries
# ─────────────────────────────────────────────

# ════════════════════════════════════════════════
# TUPLES — ordered, immutable (cannot change)
# Use () instead of []
# ════════════════════════════════════════════════

coordinates = (28.6, 77.2)    # latitude, longitude
rgb = (255, 0, 128)           # color values

# Access same as list
print(coordinates[0])         # 28.6
print(coordinates[-1])        # 77.2

# Unpacking a tuple (very common pattern!)
lat, lng = coordinates
print(f"Lat: {lat}, Lng: {lng}")

# You CANNOT change a tuple — this would crash:
# coordinates[0] = 30.0      # TypeError!

# Why use tuples? When data should never change
# e.g. days of week, coordinates, RGB values


# ════════════════════════════════════════════════
# SETS — unordered, no duplicate values
# Use {} but with only values (no key: value)
# ════════════════════════════════════════════════

unique_tags = {"python", "django", "python", "api"}
print(unique_tags)   # {'python', 'django', 'api'}
# Note: duplicate 'python' is removed automatically

# Add and remove items
unique_tags.add("fastapi")
unique_tags.discard("api")    # safe remove (no error)

# Set operations (very powerful)
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

print(a & b)    # {4, 5}         → intersection (common)
print(a | b)    # {1,2,3,4,5,6,7,8} → union (all)
print(a - b)    # {1, 2, 3}      → difference


# ════════════════════════════════════════════════
# DICTIONARIES — key-value pairs (like JSON/objects)
# Each key maps to a value. Keys must be unique.
# ════════════════════════════════════════════════

student = {
    "name": "Rashid",
    "age": 22,
    "city": "Delhi",
    "skills": ["Python", "JavaScript"]  # value can be list
}

# ── Accessing values ───────────────────────────
print(student["name"])           # 'Rashid'
print(student.get("age"))        # 22
print(student.get("score", 0))   # 0 (default if missing)

# ── Adding / updating ──────────────────────────
student["score"] = 95           # add new key
student["city"] = "Bhopal"      # update existing

# ── Removing ───────────────────────────────────
del student["score"]            # delete a key
removed = student.pop("city")   # remove + return value

# ── Looping through a dict ─────────────────────
for key, value in student.items():
    print(f"{key}: {value}")

# ── Useful dict methods ────────────────────────
print(student.keys())           # all keys
print(student.values())         # all values
print("name" in student)        # True (check key exists)


# Tip: Tuple = ordered + immutable. Set = unordered + no duplicates. Dict = key-value pairs. These three cover almost every real-world data structure you'll need.
