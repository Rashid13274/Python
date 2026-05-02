"""
Given a word, you need to judge of capitals in it is right 
or not.
we define uses  of capitals  in a word to be  right when one of 
the following cases holds:

1. ALL letters in this word are capital, like "USA",
2. All letters in this word  are capitals, like "leetcode"
3. Only the first letter in this word is capital, like "Google",
return true or false.

//  65 - 90 : A to Z.
// 97 - 122 : a to z.
"""

def detectCapital(s):
    capital = 0
    small = 0

    for i  in range(0, len(s)):
        char_code = ord(s[i])
        if(char_code >= 65 and char_code <= 90):
            capital += 1
        elif char_code >= 97 and char_code <= 122:
            small += 1
        
    return ((small == len(s)) or
            (capital == len(s)) or 
            (capital == 1 and ord(s[0]) >=65 and  ord(s[0]) <= 90))


print(detectCapital('leetcode'));  #// Should return true
print(detectCapital('USA'));  #Should return true
print(detectCapital('Google'));  #// Should return true
print(detectCapital('FlaG'));  # Should return false