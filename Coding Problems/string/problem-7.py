"""
Find the longest Common Prefix String Amongest on Array of string

Given an Array of Strings, write a method to find the longest common
prfix. If no common prefix is found, return an empty string.

Ex: 1.
Input: ['cat', 'cable', 'camera']
Output: 'ca'

Ex: 2
Input: ['not', 'dog', 'elephent']
Output: ''
"""

def longestCommonPrefix(l):
    prefix = l[0] # initially first string is prifix

    for i in range(1, len(l)):
        currrnt = l[i]
        # Shorten the prefix by removing the last character
        while not currrnt.startswith(prefix):
            prefix = prefix[:-1] # take everything except the last character

            #  If the prefix becomes empty, no common prefix exists
            if prefix == "":
                return "no prifix"
    
    return prefix

print(longestCommonPrefix(['cat', 'cable', 'camera']));  # Output: 'ca' print(longestCommonPrefix(['not', 'dog', 'elephant']));  # Output: ''
print(longestCommonPrefix(['flower', 'flow', 'flight']));  # Output: 'fl'
print(longestCommonPrefix(['dog', 'racecar', 'car']));  # Output: ''

