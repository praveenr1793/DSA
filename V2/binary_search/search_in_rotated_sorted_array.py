"""Search in Rotated Sorted Array

Given an array of distinct integers that was sorted in ascending order and
may have been rotated, return the target's zero-based index. Return -1 if
the target is absent. Use O(log n) time.

With distinct values, at least one half is sorted at every split. Use the
sorted half's endpoints to tell whether it can contain the target.
Time O(log n). Extra space O(1).

>>> search_rotated([6, 8, 1, 2, 4], 8)
1
>>> search_rotated([6, 8, 1, 2, 4], 3)
-1
>>> search_rotated([2], 2)
0
"""


def search_rotated(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        middle = (left + right) // 2
        if nums[middle] == target:
            return middle

        if nums[left] <= nums[middle]:
            if nums[left] <= target < nums[middle]:
                right = middle - 1
            else:
                left = middle + 1
        elif nums[middle] < target <= nums[right]:
            left = middle + 1
        else:
            right = middle - 1
    return -1
