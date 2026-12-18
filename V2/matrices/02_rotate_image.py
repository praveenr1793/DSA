"""Rotate Image

Transpose the square matrix, then reverse each row to rotate it 90 degrees
clockwise in place.
Time O(n^2). Extra space O(1).

>>> matrix = [[1, 2], [3, 4]]
>>> rotate(matrix)
>>> matrix
[[3, 1], [4, 2]]
"""


def rotate(matrix: list[list[int]]) -> None:
    size = len(matrix)
    for row in range(size):
        for column in range(row + 1, size):
            matrix[row][column], matrix[column][row] = matrix[column][row], matrix[row][column]

    for row in matrix:
        row.reverse()
