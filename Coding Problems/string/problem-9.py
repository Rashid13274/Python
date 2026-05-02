"""
# Problem:  Jewels  and Stones
Descriptions: 
Given two string J and S 
J - represents the type of stones that are jewels.
S - represents the stones you have.

Each character in S  is a type of stone you have.
You have  to know how many of  the stones you have are jewels.

The letters in J are guaranteed distinct, and all characters in J and S
are letters.
Letters are case sensative, so "a" is considered a different type of stone
from "A".

Ex: 1
Input: j = 'aA', s = 'aAAbbbb'
Output: 3

Ex: 2
Input:  j = 'z', s = 'ZZ'
Output: 0

Note: S AND  J  will consist of letters and have length at most 50.
The characters in J are distincts.
"""


def countNumberOfJewels(j, s):
    mp = {}
    count = 0
    for jewel in j:
        if jewel in  mp:
            mp[jewel] += 1
        else:
            mp[jewel] = 1
    
    for i in range(0, len(s)):
        char = s[i]
        if char in mp:
            count += 1

    return count

    
# j = 'aA'
# s = 'aAAbbbb'; # 3
# print(countNumberOfJewels(j, s))

j=  'z'
s = 'ZZ'
print(countNumberOfJewels(j, s))
