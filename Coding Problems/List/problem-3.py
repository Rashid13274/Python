# ────────────────────────────────────────────────────────────────
# 4 - find pairs
# write a program to find all pairs in the array
# list element are distinct and in sorted order.

# Input: list = [1,2,3,4,5,6,7];
# sum = 9;
# Output:  [2,7], [3,6], [4,5]
# ────────────────────────────────────────────────────────────────


def findPair(lst, target):
    result = []
    start = 0
    end = len(lst) - 1
    while start < end:
        sum = lst[start] + lst[end]
        if sum == target:
            result.append([lst[start], lst[end]])
            end  -= 1
        elif sum > target:
            end -= 1
        else:
            start += 1
    return result


lst = [1,2,3,4,5,6,7]
target = 9
print(findPair(lst, target))