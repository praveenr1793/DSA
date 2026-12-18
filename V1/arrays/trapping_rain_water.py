"""LeetCode 42. Trapping Rain Water

Each entry in height represents a bar one unit wide. Return the total
amount of rainwater that can collect above the bars. At each index, the
shorter of the tallest bars on either side limits the water level.

Constraints
    height contains 1 to 20,000 integers between 0 and 100,000 inclusive.

Examples
    trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) returns 6.
    trap([4, 2, 0, 3, 2, 5]) returns 9.
"""


def trap(height: list[int]) -> int:
    """Sum the water trapped above each bar using two pointers."""
    left = 0
    right = len(height) - 1
    left_max = 0
    right_max = 0
    total_water = 0

    while left <= right:
        # The shorter known wall limits water on its side of the interval.
        if left_max <= right_max:
            bar = height[left]
            left_max = max(left_max, bar)
            total_water += left_max - bar
            left += 1
        else:
            bar = height[right]
            right_max = max(right_max, bar)
            total_water += right_max - bar
            right -= 1

    return total_water


# O(n) time and O(1) extra space.
if __name__ == "__main__":
    print(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
    print(trap([4, 2, 0, 3, 2, 5]))
