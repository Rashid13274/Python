# ────────────────────────────────────────────────────────────────
# 1 - 4Sum pair | 4Sum

"""
Problem:
Given an array S of n integers, are there elements a, b, c in S such that a + b + c + d = 0? 
OR  a + b + c + d = x;

Find all unique triplets in the array which gives the sum of zero.
Note: Elements in a triplet (a,b,c,d) must be in non-descending order. (ie, a ≤ b ≤ c ≤ d)
The solution set must not contain duplicate triplets.
For example, given array S = [-2, -1, 0, 0, 1, 2],
A solution set is:
[ [ -2, -1, 1, 2 ], [ -2, 0, 0, 2 ], [ -1, 0, 0, 1 ] ]

"""

# ────────────────────────────────────────────────────────────────

# def fourSum(l, x):
#     stack = []
#     for in range(0, len(l) - 3):
#         jkd