"""Majority Element

Given a nonempty integer array nums, return the value that appears more than
len(nums) // 2 times. The input always contains such a value.

Boyer–Moore voting cancels pairs of different values. The guaranteed majority
survives because it appears more than half the time.
Time O(n). Extra space O(1).

>>> majority_element([2, 1, 1, 2, 1])
1
>>> majority_element([-7])
-7
"""


def majority_element(nums: list[int]) -> int:
    candidate = nums[0]
    votes = 0
    for num in nums:
        if votes == 0:
            candidate = num
        votes += 1 if num == candidate else -1
    return candidate
