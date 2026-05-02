""""
Check Wheather String is anagram.
1. Number of string should be same.
2. Length of each string should be same.
 ===> SILENT  ===> LISTEN  is Anagram.

"""

def is_anagram(s, t):
    if len(s) != len(t):
        return False
    
    # s = s.replace(" ", "").lower()
    # t = s.replace(" ", "").lower()

    count  = [0] * 26

    for ch in s:
        count[ord(ch) - ord('a')] += 1

    for ch in t: 
        count[ord(ch) - ord('a')] -= 1

        if count[ord(ch) - ord('a')] < 0:
            return False
    return True

s = "listen"
t = "silent"
print(is_anagram(s, t))




