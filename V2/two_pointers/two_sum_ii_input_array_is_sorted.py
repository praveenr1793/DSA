"""Two Sum II - Input Array Is Sorted

Given a list of integers `numbers` sorted in nondecreasing order and an
integer `target`, find two elements at distinct positions that add up to
`target`. Exactly one pair of positions exists. Return its one-based
indices in increasing order, using constant extra space.

Increase the smaller value when the sum is too low and decrease the larger
value when it is too high. Return one-based indices.
Time O(n). Extra space O(1).

>>> two_sum_sorted([-3, -1, 2, 7], 6)
[2, 4]
>>> two_sum_sorted([4, 4], 8)
[1, 2]
"""


def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1
    raise ValueError("No pair adds up to the target")
