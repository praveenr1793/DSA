"""Jump Game

You start at index 0 of a nonempty array nums of nonnegative integers. From
index i, you may jump forward by at most nums[i] positions. Return True if
you can reach the last index, or False otherwise.

Keep track of the farthest index any jump so far can reach. If the next
index is beyond that point, you are stuck. Otherwise, use the jump from
that index to extend your reach. Stop once the last index is within reach.
Time O(n). Extra space O(1).

>>> can_jump([2, 0, 2, 0, 0])
True
>>> can_jump([1, 0, 2])
False
>>> can_jump([0])
True
"""


def can_jump(nums: list[int]) -> bool:
    last_index = len(nums) - 1
    max_index = 0

    for index, max_jump in enumerate(nums):
        if index > max_index:
            return False

        max_index = max(max_index, index + max_jump)
        if max_index >= last_index:
            break

    return True
