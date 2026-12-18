"""Sort Colors

Given a list `nums` containing only `0`, `1`, and `2`, which represent red,
white, and blue, group equal colors in that order. The result places all
zeros first, then ones, then twos. Rearrange the list in place and return
`None`.

The Dutch national flag partition grows the regions of zeros and twos from
opposite ends. The middle scan inspects each unclassified value once.
Time O(n). Extra space O(1). Mutates the input.

>>> nums = [1, 2, 0, 2, 1, 0]
>>> sort_colors(nums)
>>> nums
[0, 0, 1, 1, 2, 2]
"""


def sort_colors(nums: list[int]) -> None:
    zero_end = current = 0
    two_start = len(nums) - 1
    while current <= two_start:
        if nums[current] == 0:
            nums[zero_end], nums[current] = nums[current], nums[zero_end]
            zero_end += 1
            current += 1
        elif nums[current] == 2:
            nums[current], nums[two_start] = nums[two_start], nums[current]
            two_start -= 1  # The value swapped into current is unclassified.
        else:
            current += 1
