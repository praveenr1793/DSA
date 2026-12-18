"""Move Zeroes

Given a list of integers `nums`, move every zero to the end while preserving
the relative order of the nonzero elements. Modify `nums` in place and
return `None`.

Keep a write pointer at the next position for a nonzero value. Swaps move
zeros to the end without changing the order of the nonzero values.
Time O(n). Extra space O(1). Mutates the input.

>>> nums = [0, 5, 0, -1, 2, 0]
>>> move_zeroes(nums)
>>> nums
[5, -1, 2, 0, 0, 0]
"""


def move_zeroes(nums: list[int]) -> None:
    write = 0
    for read, num in enumerate(nums):
        if num != 0:
            if write != read:
                nums[write], nums[read] = num, nums[write]
            write += 1
