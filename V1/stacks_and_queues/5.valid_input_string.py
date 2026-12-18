"""Valid Input String
Asked In: CiscoIntuit
Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid. An input string is valid if: Open brackets must be closed by the same type of brackets. Open brackets must be closed in the correct order.

Example:

Input: s = "()"

Input: s = "([)]"
Output: true

Output: false
Hint : For every opening parenthesis there must be one closing parenthesis is there, so use LIFO Operation
Problem level: Easy"""


def areParanthesisBalanced(expr):
    if len(expr) % 2 != 0:
        return False

    stack = []

    for s in expr:
        if s == "{":
            stack.append("}")

        elif s == "(":
            stack.append(")")

        elif s == "[":
            stack.append("]")

        elif not stack or stack.pop() != s:
            return False
    return True if not stack else False


expr = "{()}[]"
actual = areParanthesisBalanced(expr)
expected = True
print(actual)

expr = "{(){[]"
actual = areParanthesisBalanced(expr)
expected = False
print(actual)
