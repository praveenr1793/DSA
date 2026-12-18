"""Contains Duplicate

Given an integer array nums, return True if any value occurs at least twice.
Return False if all values are distinct.

Use a hash set to stop as soon as a value repeats.
Time O(n) expected. Extra space O(n).

>>> contains_duplicate([3, -2, 3])
True
>>> contains_duplicate([3, -2, 0])
False
"""


def contains_duplicate(nums: list[int]) -> bool:
    seen: set[int] = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False
