"""
Find first Non Repeating character in a string.

Given an input string, find first non-repeating character in a string.

Ex:1
Input: 'java'
OutPut: 'j'.

Input: 'webrewrite'
Output: 'b'
"""


def non_repeating_charactetr(s):
    mp = {}

    for ch in s:
        if ch in mp:
            mp[ch] += 1
        else:
            mp[ch] = 1

    for i in range(0, len(s)):
        ch = s[i]
        if ch in mp and mp[ch] == 1:
            return ch
        
    return  -1

print(non_repeating_charactetr("java"))
print(non_repeating_charactetr("webrewrite"))



