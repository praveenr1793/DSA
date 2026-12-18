"""Set Matrix Zeroes

Given a non-empty rectangular matrix of integers, find every zero in the
original matrix and set all cells in its row and column to zero. Modify
the matrix in place and return None.

Record which rows and columns must become zero in the first row and column.
Save the original zero status of those borders before using them as markers.
Time O(rows * columns). Extra space O(1).

>>> matrix = [[1, 0, 3], [4, 5, 6], [0, 8, 9]]
>>> set_zeroes(matrix)
>>> matrix
[[0, 0, 0], [0, 0, 6], [0, 0, 0]]
"""


def set_zeroes(matrix: list[list[int]]) -> None:
    rows, columns = len(matrix), len(matrix[0])
    first_row_zero = 0 in matrix[0]
    first_column_zero = any(row[0] == 0 for row in matrix)

    for row in range(1, rows):
        for column in range(1, columns):
            if matrix[row][column] == 0:
                matrix[row][0] = matrix[0][column] = 0

    for row in range(1, rows):
        for column in range(1, columns):
            if matrix[row][0] == 0 or matrix[0][column] == 0:
                matrix[row][column] = 0

    if first_row_zero:
        for column in range(columns):
            matrix[0][column] = 0

    if first_column_zero:
        for row in matrix:
            row[0] = 0


[1, 0, 3]
[4, 5, 6]
[0, 8, 9]

[0, 0, 0]
[0, 0, 6]
[0, 0, 0]
