"""
Problems: ROMAN TO Integar
Given a roman numeral, write a code to convert then into an integar value.

Symbol               value
I                     1
V                     5
X                    10
L                    50                  
C                   100
D                   500
M                   1000

Roman numerals are represented by seven  different letters (I, V X,
L,C D M).

EX: 1
Input: II 
Output: 2

Ex: 2
Input: XI
Output: 11

Ex: 3
Input: VI
Output: 6

Note : Input is guaranteed to be within range from 1 to 3999.

Description: Before solving the problems let's understand few points.
Roman numerals ae usually written largest to smallest from left to right.
For example - XII(12), VII(7), LVII(57) etc.

However, the numerals for four is not IIII, instead the number four is written
as IV.

There is six instance where substraction is used :
I can  be placed before  V (5)  and X (10) to make 4 and 9.
X can be placed before  L (50)  and C (100) to make 40 and 90.
C can be placed before  D (500)  and M (1000) to make 400 and 900.

"""

def roman_to_integer(s):
    roman_map = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }

    def is_roman(s):
        import re
        patterns = [r'IIII', r'VV', r'XXXX', r'LL', r'CCCC', r'DD', r'MMMM']
        for pattern in patterns:
            if re.search(pattern, s):
                return False
        return True

    if not is_roman(s):
        return "not a valid roman number"

    result = 0

    for i in range(len(s) - 1):
        if roman_map[s[i]] < roman_map[s[i + 1]]:
            result -= roman_map[s[i]]
        else:
            result += roman_map[s[i]]

    result += roman_map[s[-1]]

    return result