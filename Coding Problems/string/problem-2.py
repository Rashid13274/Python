"""
Check if first string is subsequence od second string.

Given a string str1 and  str2, check if str1 is subsequence of str2.

what is subsequence ?
A subsequence of string is a new string which is formed from the orignal string by deleting some(can be none)
of the characters without changing the order of the remaining characters.

for example:- 
if a string is "abcdef" then "bc" is valid sequence while "ca" is not.

ex: 1 
str1 = "abe", str2 = "abcdefgh"
return true;
"""

def validSequence(s, t):
    start = 0 
    end = len(t)
    j = 0
    while start < end:
        char = t[start]

        if s[j] == t[start]:
            j += 1
        
        start += 1
    
    return  j == len(s)


s = "abe"
t = "abcde"
# print(validSequence(s, t))




