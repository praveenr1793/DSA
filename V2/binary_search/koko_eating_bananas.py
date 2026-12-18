"""Koko Eating Bananas

Given piles of bananas and h hours, find the smallest positive integer speed
k that lets Koko finish every pile in time. Each hour she picks one pile and
eats up to k bananas from it. If she finishes that pile early, she waits until
the next hour to start another one.

Binary-search the smallest speed that finishes within h hours. Count each
pile's hours with ceil(pile / speed) because a partial batch uses a full hour.
Time O(n log(M + 1)) for largest pile M. Extra space O(1).

>>> min_eating_speed([4, 7, 10], 9)
3
>>> min_eating_speed([4, 7, 10], 3)
10
"""

from math import ceil


def min_eating_speed2(piles: list[int], h: int) -> int:
    low, high = 1, max(piles)
    while low < high:
        speed = (low + high) // 2
        hours = sum(ceil(pile / speed) for pile in piles)
        if hours <= h:
            high = speed
        else:
            low = speed + 1
    return low

def min_eating_speed(piles: list[int], h: int) -> int:
    low, high = 1, max(piles)
    answer = high
    while low <= high:
        speed = (low + high) // 2
        hours = sum(ceil(pile / speed) for pile in piles)
        if hours <= h:
            answer = speed
            high = speed - 1
        else:
            low = speed + 1
    return answer


print(min_eating_speed([4, 7, 10], 9))

print(min_eating_speed([4, 7, 10], 3))
