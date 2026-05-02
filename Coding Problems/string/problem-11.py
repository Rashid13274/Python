
"""
Problem: Lonest Substring without Repeating Characters

Descriptions: Given a string, find the length of the longest
substring without repeating characters.

Ex: 1
Input: "abcabcbb"
Output: 3 
Expalnation: the answer is 'abc', with the length of 3.

Ex: 2
Input: 'bbbbb'
Output: 1
Explanation: The answer is 'b', with the length of 1.

Ex: 3
Input: 'pwwkew'
Output: 3
Explanation the answer is 'wke' with the length of 3.
 
"""
def longest_substring_count(s):
    start = 0
    end = 0
    max_count = 0
    n = len(s)
    seen = set()

    while end < n:
        char = s[end]

        # shrink window until no duplicate
        while char in seen:
            seen.remove(s[start])
            start += 1

        seen.add(char)
        end += 1
        max_count = max(max_count, end - start)

    return max_count


print(longest_substring_count('abcabcb'))  # 3
print(longest_substring_count('pwwkew'))   # 3
print(longest_substring_count('bbbbb'))    # 1



