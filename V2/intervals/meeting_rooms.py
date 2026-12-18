"""Meeting Rooms

Given a list of meetings in any order, decide whether one person can attend
all of them. Each meeting is a pair [start, end] with start < end. Return
True if there are no time conflicts, or False if any two meetings overlap.
A meeting may begin at the exact time another meeting ends.

Sort by start time and compare neighboring meetings. A conflict occurs when
the next meeting starts before the previous one ends.
Time O(n log n). Extra space O(n) for sorting.

>>> can_attend_meetings([[5, 9], [1, 5]])
True
>>> can_attend_meetings([[2, 6], [4, 8]])
False
"""

def can_attend_meetings(intervals: list[list[int]]) -> bool:
    meetings = sorted(intervals, key=lambda meeting: meeting[0])

    for index in range(1, len(meetings)):
        previous_end = meetings[index - 1][1]
        current_start = meetings[index][0]
        if current_start < previous_end:
            return False

    return True
