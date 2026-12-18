"""3Sum

Given a list of integers `nums`, return all unique triplets of values whose
sum is zero. Each triplet uses three distinct indices. Triplets are unique
by their values, so include each combination of values only once, regardless
of order. The triplets may be returned in any order.

Sort a copy, fix one number, and find pairs with two inward-moving pointers.
Skip duplicate starting values and duplicate pairs.
Time O(n^2). Extra space O(n) for sorting, excluding the output.

>>> three_sum([-2, 0, 0, 2, 2])
[[-2, 0, 2]]
>>> three_sum([0, 0, 0, 0])
[[0, 0, 0]]
"""


def three_sum(nums: list[int]) -> list[list[int]]:
    values = sorted(nums)
    triplets = []
    for first in range(len(values) - 2):
        if values[first] > 0:
            break
        if first > 0 and values[first] == values[first - 1]:
            continue

        left, right = first + 1, len(values) - 1
        while left < right:
            total = values[first] + values[left] + values[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                triplets.append([values[first], values[left], values[right]])
                left += 1
                right -= 1
                while left < right and values[left] == values[left - 1]:
                    left += 1
                while left < right and values[right] == values[right + 1]:
                    right -= 1
    return triplets
