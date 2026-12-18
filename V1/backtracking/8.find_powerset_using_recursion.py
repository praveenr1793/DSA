# Find PowerSet Using Recursion
# Given a set of positive integers, find all its subsets.
# Asked In: MicrosoftWalmartLabs


size = 2
output = []


def backtrack(arr, curr, i, n, size):
    if len(curr) == size:
        output.append(tuple(curr))
        return

    for index in range(i, n):
        curr.append(arr[index])
        backtrack(arr, curr, index + 1, n, size)
        curr.pop()


def findPowerSet(array):
    n = len(array)
    curr = []
    for size in range(1, n + 1):
        for i in range(n):
            curr.append(array[i])
            backtrack(array, curr, i + 1, n, size)
            curr.pop()
    print(output)


if __name__ == "__main__":
    array = [1, 2, 3]
    output = []
    findPowerSet(array)
