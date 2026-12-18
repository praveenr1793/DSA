"""Kth Smallest Element in a Sorted Matrix

Given a square matrix with every row and column sorted in nondecreasing
order, return the kth smallest entry across the entire matrix. Count equal
entries separately. The rank k is one-based and extra space must be below
O(n^2) for an n-by-n matrix.

Binary-search the smallest value with at least k matrix entries at or below
it. Count with a staircase walk from the bottom-left corner.
Time O(n log(R + 1)) for an n-by-n matrix and R equal to the size of the
integer value range. Extra space O(1), including when values repeat.

>>> kth_smallest([[-2, 1, 1], [0, 1, 4], [2, 3, 5]], 5)
1
>>> kth_smallest([[7]], 1)
7
"""


def kth_smallest2(matrix: list[list[int]], k: int) -> int:
    low, high = matrix[0][0], matrix[-1][-1]
    while low < high:
        middle = (low + high) // 2
        row, column = len(matrix) - 1, 0
        count = 0
        while row >= 0 and column < len(matrix[0]):
            if matrix[row][column] <= middle:
                count += row + 1  # Everything above this entry also qualifies.
                column += 1
            else:
                row -= 1

        if count >= k:
            high = middle
        else:
            low = middle + 1
    return low


def kth_smallest(matrix: list[list[int]], k: int) -> int:
    low, high = matrix[0][0], matrix[-1][-1]
    answer = high
    while low <= high:
        middle = (low + high) // 2
        row, column = len(matrix) - 1, 0
        count = 0
        while row >= 0 and column < len(matrix[0]):
            if matrix[row][column] <= middle:
                count += row + 1  # Everything above this entry also qualifies.
                column += 1
            else:
                row -= 1

        if count >= k:
            answer = middle
            high = middle - 1
        else:
            low = middle + 1

    return answer

print(kth_smallest([[-2, 1, 1], [0, 1, 4], [2, 3, 5]], 5))
print(kth_smallest([[7]], 1))
