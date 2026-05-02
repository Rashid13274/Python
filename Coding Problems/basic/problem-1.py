# ────────────────────────────────────────────────────────────────
# 1 — Prime Number
# write a program to check whether a given number is prime or not
# ────────────────────────────────────────────────────────────────
# def is_prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True

# print(is_prime(2))
# print(is_prime(4))
# print(is_prime(5))
# print(is_prime(7))



# ────────────────────────────────────────────────────────────────
# 2 - Reverse String
# write a program to  reverse a string
# range(start, stop, step) → step is required for reverse iteration
# ────────────────────────────────────────────────────────────────

# # def reverseString(s):
# #     reversedStr = ""
# #     # return reversedStr
# #     n = len(s) -1 
# #     for i in range(n , -1, -1):
# #         reversedStr += s[i]
# #     return reverseString


# # print(reverseString("apple"))
# str = "hello"
# print(str[::-1]) # simple way to revese the string.

# ────────────────────────────────────────────────────────────────
# 3 - Palindrome
# write a program to check whether a given string is Plindrome or not.
# ────────────────────────────────────────────────────────────────

# def palindrome(s):
#     reversedStr = s[::-1]
#     if s == reversedStr:
#         print("plindrome")
#     print("not plindrome")

# palindrome("racecard")


# ────────────────────────────────────────────────────────────────
# 4 - Fibonacci series
# write a program to print fibonacci number.
# ────────────────────────────────────────────────────────────────

# def fib(n):
#     a = 0
#     b = 1
#     for i in range(0, n+1):
#         print(f"{a}  ")
#         c = a + b
#         a = b 
#         b = c

# fib(5)


# ────────────────────────────────────────────────────────────────
# 4 - reverse an  Array
# write a program to reverse an array.
# ────────────────────────────────────────────────────────────────

# def reverseList(l):
#     reverseList = []
#     j = 0
#     n = len(l) - 1
#     for i in range(n, -1, -1):
#         reverseList.append(l[i])
#     return reverseList

# # print(reverseList([1,2,3,4,5]))
# l = [1,2,3,4,5]
# print(l[::-1])


# ────────────────────────────────────────────────────────────────
# 4 - prime number
# write a program to generate a list of prime numbers.

# range(start, stop, step)
# start → where loop begins
# stop → stops before this value
# step → how much to move each time
# ────────────────────────────────────────────────────────────────

# def sieve_of_eratosthenes(n):
#     # Step 1: assume all numbers are prime
#     isPrime = [True] * (n + 1)
#     isPrime[0] = isPrime[1] = False  # 0 and 1 are not prime

#     # Step 2: iterate till √n
#     for i in range(2, int(n**0.5) + 1):
#         if isPrime[i]:
#             # Step 3: mark multiples of i as False
#             for j in range(i * i, n + 1, i):
#                 isPrime[j] = False

#     # Step 4: collect all prime numbers
#     primes = []
#     for i in range(2, n + 1):
#         if isPrime[i]:
#             primes.append(i)

#     return primes


# print(sieve_of_eratosthenes(30))



# ────────────────────────────────────────────────────────────────
# 4 - rotate an array clockwise with given times.
# write a program to  clockwise with given tiems.
# ────────────────────────────────────────────────────────────────

# def rotateList(l, t):
#     n = len(l)
#     res = []
#     for i in range(0, t):
#         res.append(l[n - t + i])
#     j = 0
#     for  i in range(t, n):
#         res.append(l[j])
#         j += 1
#     return  res

# print(rotateList([1,2,3,4,5], 3))

# sum of digit
# reverse words
# remove duplicate form array

# ────────────────────────────────────────────────────────────────
# 4 - Sum of Digit
# write a program for Sum of Digit
# ────────────────────────────────────────────────────────────────

# def sumOfDigit(n):
#     sum = 0
#     while n > 0:
#         digit = n % 10
#         sum += digit
#         n = n // 10
#     return  sum

# print(sumOfDigit(123))

# ────────────────────────────────────────────────────────────────
# 4 - reverse sentence
# write a program for reverse sentence
# ────────────────────────────────────────────────────────────────

# def reverseSentence():
    # str = "this is beautiful gardern"
    # splitted = str.split(' ')
    # return s[::-1]


# ────────────────────────────────────────────────────────────────
# 4 - Remove Duplicate from list
# write a program to Remove Duplicate from list
# ────────────────────────────────────────────────────────────────

# def remove_duplicate(l):
#     res = []
#     n = len(l)

#     for i in range( 0, n):
#         isDuplicate = False
#         for j in range (0, len(res)):
#             if res[j] == l[i]:
#                 isDuplicate = True
#                 break
#         if not isDuplicate:
#             res.append(l[i])
#     return res

# print(remove_duplicate([1,2,3,4,4,5,5,6,7,8]))



        
        


