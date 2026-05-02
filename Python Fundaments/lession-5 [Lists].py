
# Lists

# ─────────────────────────────────────────────
# LESSON 5 — Lists
# A list stores multiple values in one variable.
# Items are ordered, indexed, and changeable.
# Lists can hold mixed data types.
# ─────────────────────────────────────────────

# ── Creating lists ─────────────────────────────
fruits = ["apple", "banana", "mango", "cherry"]
numbers = [10, 20, 30, 40, 50]
mixed  = [1, "hello", True, 3.14]   # mixed types
empty  = []                          # empty list

# ── Accessing items (indexing) ─────────────────
print(fruits[0])      # 'apple'   (first item)
print(fruits[-1])     # 'cherry'  (last item)
print(fruits[1:3])    # ['banana', 'mango'] (slicing)

# ── Modifying items ────────────────────────────
fruits[1] = "grapes"          # replace 'banana'
print(fruits)   # ['apple', 'grapes', 'mango', 'cherry']

# ── Adding items ───────────────────────────────
fruits.append("kiwi")         # add to END of list
fruits.insert(1, "orange")    # insert at index 1
print(fruits)   # ['apple','orange','grapes','mango','cherry','kiwi']

# Combine two lists together
veggies = ["carrot", "potato"]
all_food = fruits + veggies    # creates a new list
print(all_food)

# ── Removing items ─────────────────────────────
fruits.remove("mango")        # remove by VALUE
popped = fruits.pop()         # remove & return LAST item
print(popped)                 # 'kiwi'
del fruits[0]                 # delete by INDEX

# ── Useful list methods ────────────────────────
nums = [3, 1, 4, 1, 5, 9, 2, 6]

print(len(nums))              # 8   → total items
print(max(nums))              # 9   → largest value
print(min(nums))              # 1   → smallest value
print(sum(nums))              # 31  → sum of all

nums.sort()                   # sort ascending (in place)
print(nums)   # [1, 1, 2, 3, 4, 5, 6, 9]

nums.sort(reverse=True)       # sort descending
print(nums)   # [9, 6, 5, 4, 3, 2, 1, 1]

nums.reverse()                # reverse the order
print(nums.count(1))          # 2   → how many 1s

# ── Check membership ───────────────────────────
print("apple" in fruits)     # True or False

# ── Copy a list (important!) ───────────────────
# DO NOT do: copy = original (both point to same list!)
original = [1, 2, 3]
copy = original.copy()        # safe copy
copy.append(99)
print(original)  # [1, 2, 3]  — original not changed
print(copy)      # [1, 2, 3, 99]

# Tip: Lists are ordered and mutable — you can change, add, remove items. Index starts at 0. Negative index -1 gives the last item.
