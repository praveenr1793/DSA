"""Subarray Sum Equals K

Given a list of integers `nums` and an integer `k`, return the number of
non-empty contiguous subarrays whose elements sum to `k`. Count each pair
of start and end indices separately, even if two subarrays have the same
elements. The list may contain positive numbers, negative numbers, and zeros.

The sum of a subarray is the running sum at its end minus the prefix sum
before its start. For each running sum, count how many earlier prefixes
have sum `running_sum - k`.
Time O(n) expected. Extra space O(n).

>>> subarray_sum([3, -1, -2, 3], 3)
3
>>> subarray_sum([0, 0, 0], 0)
6
"""


def subarray_sum(nums: list[int], k: int) -> int:
    # The empty prefix lets us count subarrays that start at index 0.
    prefix_counts = {0: 1}
    running_sum = 0
    subarray_count = 0

    for number in nums:
        running_sum += number
        needed_prefix_sum = running_sum - k
        subarray_count += prefix_counts.get(needed_prefix_sum, 0)

        # Record this prefix after counting so each subarray is non-empty.
        prefix_counts[running_sum] = prefix_counts.get(running_sum, 0) + 1

    return subarray_count
