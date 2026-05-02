# ────────────────────────────────────────────────────────────────
# 1 -  Reverse Polish Notation

"""
Evaluate the value of an arithmetic expression in Reverse Polish Notation. Valid 
operators are +,-, *, /. Each operand may be an integer or another expression. For

 example:
 ["2", "1", "+", "3", "*"]-> ((2 + 1) * 3)-> 9
 ["4", "13", "5", "/", "+"]-> (4 + (13 / 5))-> 6
"""
# ────────────────────────────────────────────────────────────────
def polish_notation(arr):
    stack = []
    operators = "+-*/"

    for val in arr:
        if val not in operators:
            stack.append(int(val))
        else:
            value1 = stack.pop()
            value2 = stack.pop()

            if val == '+':
                res = value2 + value1
            elif val == '-':
                res = value2 - value1
            elif val == '*':
                res = value2 * value1
            elif val == '/':
                # mimic JS Math.floor behavior for division
                # res = int(value2 / value1)
                res =  value2 // value1

            stack.append(res)

    return stack.pop()


# Test cases
arr1 = ["2", "1", "+", "3", "*"]
arr2 = ["4", "13", "5", "/", "+"]

print(polish_notation(arr1))  # 9
print(polish_notation(arr2))  # 6