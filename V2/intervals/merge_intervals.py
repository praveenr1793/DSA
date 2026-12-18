"""Merge Intervals

Given intervals in any order, combine all overlapping ranges. Each interval
is a pair [start, end] with start <= end. Endpoints are included, so two
intervals that touch at one endpoint must also be merged.

Return disjoint intervals that cover exactly the same points as the input.
When several intervals overlap in a chain, merge the whole chain into one
range.

Sort by start time so each interval can overlap only the last merged group.
Time O(n log n). Extra space O(n) for sorting, excluding the output.

>>> merge_intervals([[9, 11], [2, 4], [4, 7], [3, 5]])
[[2, 7], [9, 11]]
>>> merge_intervals([])
[]
"""

from operator import itemgetter


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    merged: list[list[int]] = []
    for start, end in sorted(intervals, key=itemgetter(0)):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
