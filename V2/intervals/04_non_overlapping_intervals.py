"""Non-overlapping Intervals

Given a list of intervals [start, end] with start < end, remove the fewest
intervals needed so that all remaining intervals are compatible. Two
intervals can both stay if one ends at or before the other starts.

Return the number of intervals removed. You can remove any intervals, and
each retained interval keeps its original start and end times.

Keep as many compatible intervals as possible by always choosing the one that
finishes earliest, leaving the most room for later choices.
Time O(n log n). Extra space O(n) for sorting.

>>> erase_overlap_intervals([[1, 8], [1, 2], [2, 3], [3, 4]])
1
>>> erase_overlap_intervals([[1, 2], [1, 2], [1, 2]])
2
"""


def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    sorted_intervals = sorted(intervals, key=lambda interval: interval[1])
    last_end = float("-inf")
    removed = 0

    for start, end in sorted_intervals:
        if start >= last_end:
            last_end = end
        else:
            removed += 1

    return removed
