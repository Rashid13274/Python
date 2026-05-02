
"""
FIND DUPLICATE CHARACTERS IN STRING.
Ex:1 
Input: str = 'java' 
Output: duplicate character = a;

Ex:2
Input: str = 'programming'
Output: duplicate character = r,m g;
"""

def find_duplicate_charactar(s):
    mp = { }
    res = []
    for ch in s:
        if ch in mp:
            mp[ch] += 1
        else:

            mp[ch] = 1
    for key , value in mp.items():
        if value > 1:
            res.append(key)

    return res
            



str = 'programming'
print(find_duplicate_charactar(str))