# ────────────────────────────────────────────────────────────────
# 1 -  3sum pair | 3Sum

"""
3Sum
Problem:
Given an array S of n integers, are there elements a, b, c in S such that a + b + c = 0? 
OR  a + b + c = x;

Find all unique triplets in the array which gives the sum of zero.
Note: Elements in a triplet (a,b,c) must be in non-descending order. (ie, a ≤ b ≤ c)
The solution set must not contain duplicate triplets.
For example, given array S = {-1 0 1 2-1-4},
A solution set is:
(-1, 0, 1)
(-1,-1, 2)
"""
# ────────────────────────────────────────────────────────────────

def threeSum(l, x):
    stack = []
    l.sort() # Ensure numerical sorting

    for i in range(0, len(l)-2 ): # l.length - 2 to avoid unnecessary iterations
        # Skip duplicates for the main loop
        if i > 0 and l[i] == l[i - 1]: 
            continue

        start =  i + 1
        end = len(l) -1
        target =  x - l[i]
        # x  = a + b  + c
        # x - c = a + b

        while start < end:
            summ = l[start] + l[end]
            if target == summ:
                stack.append([l[i], l[start], l[end]])
                start += 1
                end -= 1
            
            elif summ > target:
                end -= 1

            else:
                start += 1
        
    return stack
        
            

# l = [1, 4, 6, 1, 4, 6, 45, 10, 8, 4]; 
# x = 15

l = [-1, 0, 1, 2, - 1, - 4]
x = 0
# tripletSumPair(arr, sum) // Expected Output: [[-1, 0, 1], [-1, -1, 2] ]


print(threeSum(l, x))

