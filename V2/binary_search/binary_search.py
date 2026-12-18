"""Binary Search

Given an ascending array of distinct integers and a target, return the
target's zero-based index, or -1 if it is absent. Use O(log n) time.

Discard the half that cannot contain the target in the sorted array.
Time O(log n). Extra space O(1).

>>> binary_search([-6, 0, 3, 10], 3)
2
>>> binary_search([-6, 0, 3, 10], 1)
-1
"""


def binary_search(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        middle = (left + right) // 2
        if nums[middle] == target:
            return middle
        if nums[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1
