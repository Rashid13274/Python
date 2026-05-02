"""
# FIND ALL Anagrams in string.

-> Order of output doesn't matter,

# What is Anagram ?
Two strings are said to be anagram at each other, if it contains same 
character only the order of characters in both the string is different.
For example - (car, rac)

Example:
Input: s = 'cbaebabacd'  p  ='abc'
Output: [0, 6]

 Example:
 Input:  s = 'abab' p = 'ab'
 Output: [0, 1,2];
"""

def find_all_anagram(s, p):
    sList = [0] * 26
    pList = [0] * 26

    for i in range(0, len(p)):
        sList[ord(s[i]) - ord('a')] += 1
        pList[ord(p[i]) - ord('a')] += 1
    
    windowLen = len(s) - len(p)



    res = []
    for i in range(0, windowLen + 1):
        if anagram(sList, pList): # pyright: ignore[reportUndefinedVariable]
            res.append(i)

        if i < windowLen:
            sList[ord(s[i]) - ord('a')]  -= 1
            sList[ord(s[i + len(p)]) - ord('a')] += 1
        
    return res

            
def anagram(sl, pl):
    for i in range(len(sl)):
        if sl[i] != pl[i]:
            return False
        
    return True


# s = 'abab'
# p = 'ab'

# print(find_all_anagram(s, p)) # // Output: [0, 1, 2]

s = 'cbaebabacd'
p = 'abc'

print(find_all_anagram(s, p)) #  Output: [0, 6]


# // console.log(test(p, s));
# // console.log(countAnagram(p, s));  // Output: [0, 1, 2]
# console.log(test(p, s));  // Output: [0, 1, 2]




        

    


   

