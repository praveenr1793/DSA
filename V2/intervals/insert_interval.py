"""Insert Interval

Given a list of disjoint intervals sorted by start time and one new interval,
insert the new interval and merge every range that overlaps it. Each interval
is a pair [start, end] with start <= end. The input list may be empty.

Two intervals that share an endpoint overlap. Return the resulting intervals
in start-time order, with each point from the original list or new interval
covered by exactly one result interval.

Walk the sorted, non-overlapping input once. Copy intervals before the new
one, merge intervals that touch it, and copy the remaining intervals.
Time O(n). Extra space O(1) excluding the output.

>>> insert_interval([[1, 2], [4, 5], [8, 9]], [2, 8])
[[1, 9]]
>>> insert_interval([], [4, 6])
[[4, 6]]
"""


def insert_interval(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:
    start, end = new_interval
    merged = []
    index = 0

    while index < len(intervals) and intervals[index][1] < start:
        merged.append(intervals[index].copy())
        index += 1

    while index < len(intervals) and intervals[index][0] <= end:
        current_start, current_end = intervals[index]
        start = min(start, current_start)
        end = max(end, current_end)
        index += 1
    merged.append([start, end])

    while index < len(intervals):
        merged.append(intervals[index].copy())
        index += 1
    return merged
