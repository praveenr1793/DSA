"""Maximum Sum of Subarrays of Size K

Given a list of integers `nums` and an integer `k` with
`1 <= k <= len(nums)`, return the largest sum of any contiguous subarray of
exactly `k` elements. The maximum can be negative.

Update the sum of a fixed-size window by adding and removing one value per move.
Time O(n). Extra space O(1).

>>> max_subarray_sum([5, -3, 4, 9, -2], 2)
13
>>> max_subarray_sum([-6, -4, -5], 2)
-9
"""


def max_subarray_sum(nums: list[int], k: int) -> int:
    # Start with a valid sum so all-negative inputs are handled correctly.
    best_sum = sum(nums[index] for index in range(k))
    window_sum = 0
    left = 0

    for right, number in enumerate(nums):
        window_sum += number

        if right - left + 1 == k:
            # Evaluate the full window before sliding it forward.
            best_sum = max(best_sum, window_sum)
            window_sum -= nums[left]
            left += 1

    return best_sum
