"""Two Sum

Given an integer array nums and a target, return the two zero-based indices
whose values add up to target. Exactly one pair exists. The indices must be
distinct, and you may return them in either order.

Use a hash map of values already seen to find each value's complement.
Time O(n) expected. Extra space O(n).

>>> two_sum([4, 1, 8, 3], 7)
[0, 3]
>>> two_sum([5, 5], 10)
[0, 1]
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], index]
        seen[num] = index
    raise ValueError("No pair adds up to the target")
