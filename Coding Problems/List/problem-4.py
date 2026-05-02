# ────────────────────────────────────────────────────────────────
# 4 - second smallest in List
# Find Second Smallest Number in an List.
# lst = [-1,7,1,34,18]

# Mathod: Traverse an array and keep two flag smallest and second smallest.
# The Time Complexcity of this approach is  O(n).
# ────────────────────────────────────────────────────────────────

def two_smallest(arr):
    first = float('inf')
    second = float('inf')

    for num in arr:
        if num < first:
            second = first
            first = num
        elif num < second and num != first:
            second = num

    return first, second


    print(two_smallest([5, 2, 8, 1, 3]))
