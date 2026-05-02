
"""
 Problem: Ransom Note

# Description:
Given an arbitrary ransom note string and another string containing
letters from all the magzines, write a function that will return
true if the ransom note can costructed from the magzines, otherwise,
it will return false.
Each letter in the magzines can only be used once in your  ransom
note.

Note: 
You may assume that both strings contain only lowercase letters.

Ex:1
Input: ransomNote = 'a' magzine = 'b'
Output: canConstruct('a', 'b') : false

Ex:2
Input: ransomNote = 'aa', magzine = 'ab'
Output: canConstruct('aa', 'ab'): false

Ex: 3
Input: ransomNote = 'aa', magzine  = 'aab'
Output: canConstruct('aa', 'aab'): true
"""

def canConstruct(ransomNote, magzine):
    mp = {}
    j = 0
    for char in magzine:
        if char in mp:
            mp[char] = mp.get(char, 0) + 1  # “Take current count of ch (or 0 if not present), then add 1 and store it back

        else:
            mp[char] = 1
        

        for i in range(0, len(ransomNote)):
            char = ransomNote[i]
            if char in mp and mp[char] > 0:
                mp[char] = mp.get(char, 0)  -1
                j += 1

    return j == len(ransomNote)


print(canConstruct('a', 'b'));    # Output: false
print(canConstruct('aa', 'ab'));   # Output: false
print(canConstruct('aa', 'aab'));  # Output: true
            


        