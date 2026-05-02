"""
Given an array of strings, group anagram together.
Input: ['eat', 'tea', 'ton', 'ate', 'not', 'bat'];
Output: 
[
['ate', 'eat', 'tea']
['nat', 'tan']
['bat']
]
"""

def groupAnagram(l):
    mp = {}

    for word in l:
        sortedWord = ''.join(sorted(word))
        if sortedWord in mp:
            "do some operation"
            mp[sortedWord].append(word)
        else:
            mp[sortedWord] = [word]
    
    return mp.values()

print(groupAnagram(['eat', 'tea', 'ton', 'ate', 'not', 'bat']))