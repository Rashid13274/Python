
# ────────────────────────────────────────────────────────────────
# 1 -  TwoSum pair | TwoSum

"""
problem: 
 Given an array of integers, find two numbers such that they add up to a specific target
 number.
 The function twoSum should return indices of the two numbers such that they add
 upto the target, where index1 must be less than index2. Please note that your returned
 answers (both index1 and index2) are not zero-based.
 For example:
 Input: numbers={2, 7, 11, 15}, target=9
 Output: index1=1, index2=2 
"""
# ────────────────────────────────────────────────────────────────

def twoSum(l, target):
    # Create a dictionary to store the indices of the numbers
    num_dict = {}
    
    # Iterate through the list of numbers
    for i, num in enumerate(l):
        # Calculate the complement of the current number
        complement = target - num
        
        # Check if the complement is already in the dictionary
        if complement in num_dict:
            # If it is, return the indices (1-based)
            return [num_dict[complement] + 1, i + 1]
        
        # Otherwise, add the current number and its index to the dictionary
        num_dict[num] = i
    
    # If no solution is found, return an empty list
    return []

    

l = [2, 7, 11, 15]
target  = 9
print(twoSum(l, target))




def twoSum(l, target):
    mp = {}  # avoid using name 'map'

    for i in range(len(l)):
        complement = target - l[i]

        if complement in mp:
            return [mp[complement], i]
        else:
            mp[l[i]] = i

    return -1


l = [2, 7, 11, 15]
target = 9
print(twoSum(l, target))