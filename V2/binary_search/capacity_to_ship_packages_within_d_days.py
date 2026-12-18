"""Capacity To Ship Packages Within D Days

Given positive package weights in shipping order, find the smallest daily
weight limit that lets you ship all packages within the given number of days.
Packages stay in order and each package must ship whole on one day.

Binary-search for capacity. For each candidate, load packages in order and
start a new day only when the next package would overflow the current load.
Time O(n log(R + 1)) for R = sum(weights) - max(weights) + 1. Extra space O(1).

>>> ship_within_days([7, 1, 5, 2], 2)
8
>>> ship_within_days([7, 1, 5, 2], 1)
15
"""


def ship_within_days(weights: list[int], days: int) -> int:
    low, high = max(weights), sum(weights)
    # The smallest feasible capacity stays inside [low, high]. If capacity
    # works, it could be the answer, so keep it with high = capacity.
    # With weights [1, 1, 1] and 2 days, capacity 2 works. Setting high to
    # capacity - 1 would end this loop and return 1, which needs 3 days.
    # The alternative while low <= high loop can use high = capacity - 1
    # and return low after the bounds cross.
    while low < high:
        capacity = (low + high) // 2
        days_needed, load = 1, 0
        for weight in weights:
            if load + weight > capacity:
                days_needed += 1
                load = 0
            load += weight

        if days_needed <= days:
            high = capacity
        else:
            low = capacity + 1
        # print(low, high)
    return low

def ship_within_days2(weights: list[int], days: int) -> int:
    low, high = max(weights), sum(weights)
    # The smallest feasible capacity stays inside [low, high]. If capacity
    # works, it could be the answer, so keep it with high = capacity.
    # With weights [1, 1, 1] and 2 days, capacity 2 works. Setting high to
    # capacity - 1 would end this loop and return 1, which needs 3 days.
    # The alternative while low <= high loop can use high = capacity - 1
    # and return low after the bounds cross.
    answer = high
    while low <= high:
        capacity = (low + high) // 2
        days_needed, load = 1, 0
        for weight in weights:
            if load + weight > capacity:
                days_needed += 1
                load = 0
            load += weight

        if days_needed <= days:
            answer = capacity
            high = capacity -1
        else:
            low = capacity + 1
        # print(low, high)
    return answer


print(ship_within_days([7, 1, 5, 2], 2))
