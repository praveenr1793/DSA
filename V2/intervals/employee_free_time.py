"""Employee Free Time

Given schedule, a list of employee schedules, find the times when everyone
is free. Each employee's schedule contains busy periods written as [start,
end] pairs. The periods for one employee are sorted by start time and do
not overlap. Busy periods from different employees can overlap.

Return the shared free periods as [start, end] pairs sorted by start time.
Include only gaps of positive duration bounded by busy periods on both
sides. Return an empty list when there is no such gap.

Merge each employee's sorted schedule with a min-heap. A finite common
free interval starts when the merged busy time ends and ends at the next start.
Time O(N log(k + 1)) for N intervals from k employees with nonempty schedules.
Extra space O(k) excluding the output.

>>> employee_free_time([[[1, 3], [8, 10]], [[2, 4], [6, 7]]])
[[4, 6], [7, 8]]
>>> employee_free_time([[[1, 2]], [[2, 4]]])
[]
"""

from heapq import heapify, heappop, heappush


def employee_free_time(schedule: list[list[list[int]]]) -> list[list[int]]:
    print(schedule)
    pending = [(*shifts[0], employee, 0) for employee, shifts in enumerate(schedule) if shifts]
    print(pending)
    if not pending:
        return []
    heapify(pending)

    free_time = []
    busy_end = pending[0][0]
    while pending:
        start, end, employee, shift = heappop(pending)
        if start > busy_end:
            free_time.append([busy_end, start])
        busy_end = max(busy_end, end)

        next_shift = shift + 1
        if next_shift < len(schedule[employee]):
            next_start, next_end = schedule[employee][next_shift]
            heappush(pending, (next_start, next_end, employee, next_shift))
    return free_time


def employee_free_time_sorted(schedule: list[list[list[int]]]) -> list[list[int]]:
    """Sort all busy intervals by start time and return the gaps between them.

    Overlapping or touching intervals extend the current busy period.
    Time O(N log N) and extra space O(N) for N busy intervals.

    >>> employee_free_time_sorted([[[1, 3], [8, 10]], [[2, 4], [6, 7]]])
    [[4, 6], [7, 8]]
    >>> employee_free_time_sorted([[[1, 2]], [[2, 4]]])
    []
    """
    intervals = []
    for shifts in schedule:
        intervals.extend(shifts)

    if not intervals:
        return []

    intervals.sort(key=lambda interval: interval[0])
    free_time = []
    busy_end = intervals[0][0]
    print(intervals, busy_end)
    for start, end in intervals:
        if start > busy_end:
            free_time.append([busy_end, start])
        busy_end = max(busy_end, end)

    return free_time


print(employee_free_time_sorted([[[1, 3], [8, 10]], [[2, 4], [6, 7]]]))
