# ────────────────────────────────────────────────────────────────
# 1 -  Maximum Subarray

"""
 Given an integer array nums, find the subarray with the largest
 sum, and return its sum.

 Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
 Output: 6
 Explanation: The subarray [4,-1,2,1] has the largest sum 6.
 
 Input: nums = [1]
 Output: 1
 Explanation: The subarray [1] has the largest sum of 1.
"""
# ────────────────────────────────────────────────────────────────

def maxMSubArraySum(lst):
    if(len(lst) == 0):
        return 0
    maxMsum = lst[0]  # Initialize maxMsum with first elemnet
    currentSum = lst[0]  # Initialize currentSum with first element

    # start from second element
    for i in range(1, len(lst)):
        # Either the extend previous subarray  or start a new subarray
        currentSum = max(lst[i], currentSum + lst[i] )
        maxMsum =  max(maxMsum, currentSum)
    return maxMsum



lst = [-2,1,-3,4,-1,2,1,-5,4]
print(maxMSubArraySum(lst))
