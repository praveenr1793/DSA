"""Valid Triangle Number

Given a list of nonnegative integers `nums`, count how many sets of three
distinct indices can supply the side lengths of a triangle. The two shorter
sides must add up to strictly more than the longest side. Count different
sets of indices separately, even when they produce the same side lengths.

Fix the largest side. When the two smaller sides sum to more than it,
every larger choice for the left side up to the right pointer also works.
Time O(n^2). Extra space O(n) for a sorted copy.

>>> triangle_number([2, 2, 3, 4])
3
>>> triangle_number([0, 1, 1, 2])
0
"""


def triangle_number(nums: list[int]) -> int:
    sides = sorted(nums)
    count = 0
    for largest in range(2, len(sides)):
        left, right = 0, largest - 1
        while left < right:
            if sides[left] + sides[right] > sides[largest]:
                count += right - left
                right -= 1
            else:
                left += 1
    return count
