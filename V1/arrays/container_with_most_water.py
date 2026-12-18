"""LeetCode 11. Container With Most Water

Each index represents a vertical line with the corresponding height.
Choose two lines that can hold the most water between them. The amount
they hold is their distance apart multiplied by the shorter height.
Return the largest amount over all pairs.

Constraints
    height contains 2 to 100,000 integers between 0 and 10,000 inclusive.

Examples
    max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) returns 49.
    max_area([1, 1]) returns 1.
"""


def max_area(height: list[int]) -> int:
    """Find the maximum area by moving inward from both ends."""
    left = 0
    right = len(height) - 1
    best_area = 0

    while left < right:
        left_height = height[left]
        right_height = height[right]
        width = right - left
        area = width * min(left_height, right_height)
        best_area = max(best_area, area)

        # Keeping the shorter line would cap the height as the width shrinks.
        if left_height <= right_height:
            left += 1
        else:
            right -= 1

    return best_area


# O(n) time and O(1) extra space.
if __name__ == "__main__":
    print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))
    print(max_area([1, 1]))
