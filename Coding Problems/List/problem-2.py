# ───────────────────────────────────────────────────────────────────────────────
# 1 - Delete an Element
# write a program to create an array that contains  common element of all the distinct sized three array, note that 
# all the element in the  resultant array should not contains  duplicate value;
# Input:
# arr1 = [1,5,10,20,40,80];
# arr2 = [6,7,20,80,100];
# arr3 = [3,4,15, 20, 30,70, 80, 120]
# ───────────────────────────────────────────────────────────────────────────────

def commonElement(l1,l2, l3):
    s1   = set(l1)
    s2 = set(l2)
    s3 = set(l3)
    temp = s1 & s2  # intersection operatrion.
    res = temp & s3
    return res

l1 = [1,5,10,20,40,80]
l2 = [6,7,20,80,100]
l3 = [3,4,15, 20, 30,70, 80, 120]
print(commonElement(l1,l2,l3))  # {80, 20}
