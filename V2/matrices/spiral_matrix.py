"""Spiral Matrix

Visit each outer edge in order, then move the bounds inward. Recheck the
bounds before visiting the bottom and left edges of a partial layer.
Time O(rows * columns). Extra space O(1) excluding the output.

>>> spiral_order([[1, 2], [3, 4], [5, 6]])
[1, 2, 4, 6, 5, 3]
>>> spiral_order([[7, 8, 9]])
[7, 8, 9]
>>> spiral_order([[1], [2], [3]])
[1, 2, 3]
"""


def spiral_order(matrix: list[list[int]]) -> list[int]:
    if not matrix or not matrix[0]:
        return []

    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    result = []

    while top <= bottom and left <= right:
        for column in range(left, right + 1):
            result.append(matrix[top][column])
        top += 1

        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1

        if top <= bottom:
            for column in range(right, left - 1, -1):
                result.append(matrix[bottom][column])
            bottom -= 1

        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1
    return result

print(spiral_order([[1, 2], [3, 4], [5, 6]]))
