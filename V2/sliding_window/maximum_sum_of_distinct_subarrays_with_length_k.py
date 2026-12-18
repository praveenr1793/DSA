"""Maximum Sum of Distinct Subarrays With Length K

Given a list of positive integers `nums` and an integer `k` with
`1 <= k <= len(nums)`, find the largest sum of a contiguous subarray that
has exactly `k` elements and contains each value at most once. Return 0 if
there is no such subarray.

Track the sum and frequencies of a window with at most `k` elements. It
contains `k` distinct values when the frequency dictionary has `k` keys.
Time O(n) expected. Extra space O(k).

>>> maximum_subarray_sum([3, 3, 2, 1, 7], 3)
10
>>> maximum_subarray_sum([5, 5, 5], 2)
0
"""


def maximum_subarray_sum(nums: list[int], k: int) -> int:
    window_counts: dict[int, int] = {}
    left = 0
    window_sum = 0
    best_sum = 0

    for right, number in enumerate(nums):
        # Expand the window with the next number.
        window_sum += number
        window_counts[number] = window_counts.get(number, 0) + 1

        if right - left + 1 == k:
            # Evaluate the full window before sliding it forward.
            if len(window_counts) == k:
                best_sum = max(best_sum, window_sum)

            outgoing_number = nums[left]
            window_sum -= outgoing_number
            window_counts[outgoing_number] -= 1
            if window_counts[outgoing_number] == 0:
                del window_counts[outgoing_number]
            left += 1

    return best_sum
