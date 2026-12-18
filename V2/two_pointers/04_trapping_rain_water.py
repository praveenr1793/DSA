"""Trapping Rain Water

Given a list of nonnegative heights, treat each height as a vertical bar
of width one. After rain falls, water collects in dips between bars and
can flow off either end. Return the total number of units of water trapped
above the bars.

Track the highest walls from both directions. Process the side with the
smaller maximum because the opposite side already has a sufficient wall.
Time O(n). Extra space O(1).

>>> trap([3, 0, 2, 0, 4])
7
>>> trap([1, 2, 3])
0
"""


def trap(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    left_max = right_max = water = 0
    while left <= right:
        if left_max <= right_max:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water
