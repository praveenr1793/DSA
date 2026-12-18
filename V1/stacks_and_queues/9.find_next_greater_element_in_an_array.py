"""Find Next Greater Element in an Array
Asked In: AmazonUberIntuit
Given an array, print the Next Greater Element for every element. The Next greater Element for an element a is the first greater element on the right side of a in array. Elements for which no greater element exist, consider next greater element as -1

Example:

Input : 1 3 2 4
Output : 3 4 4 -1
Hint : LIFO operation can do this task easily 
Problem level: Medium"""


def printNGE(arr):
    N = len(arr)
    stack = [0]
    output = [None] * N

    for i in range(1, N):
        while stack and arr[stack[-1]] < arr[i]:
            ind = stack.pop()
            output[ind] = arr[i]

            print(f"{arr[ind]}'s next greater element is {arr[i]}")
        stack.append(i)

    while stack:
        output[stack.pop()] = -1
    return output


arr = [11, 13, 21, 3]
print(f"Original: {arr}")
actual = printNGE(arr)
expected = [13, 21, -1, -1]
print(f"Output: {expected}")

print()

print(f"Original: {arr}")
arr = [1, 3, 2, 4]
actual = printNGE(arr)
expected = [3, 4, 4, -1]
print(f"Output: {expected}")
