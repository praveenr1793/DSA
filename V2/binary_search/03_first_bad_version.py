"""First Bad Version

Versions are numbered 1 through n. At least one version is bad, and all
versions after the first bad one are also bad. Find the first bad version
using as few calls as possible to is_bad_version(version).

The first bad version is the first true point of a monotone predicate.
The caller supplies the predicate so the solution also runs outside LeetCode.
Uses O(log n) predicate calls and O(1) extra space.

>>> first_bad_version(20, lambda version: version >= 13)
13
>>> first_bad_version(1, lambda version: True)
1
"""

from typing import Callable


def first_bad_version2(n: int, is_bad_version: Callable[[int], bool]) -> int:
    low, high = 1, n
    # The first bad version stays inside [low, high]. A bad middle could
    # be the answer, so keep it with high = middle. For n = 3 and first
    # bad version 2, high = middle - 1 would end this loop and return 1.
    # The alternative while low <= high loop can use high = middle - 1
    # and return low after the bounds cross.
    while low < high:
        middle = (low + high) // 2
        if is_bad_version(middle):
            high = middle
        else:
            low = middle + 1
    return low


def first_bad_version(n: int, is_bad_version: Callable[[int], bool]) -> int:
    low, high = 1, n
    # The first bad version stays inside [low, high]. A bad middle could
    # be the answer, so keep it with high = middle. For n = 3 and first
    # bad version 2, high = middle - 1 would end this loop and return 1.
    # The alternative while low <= high loop can use high = middle - 1
    # and return low after the bounds cross.
    answer = high
    while low <= high:
        middle = (low + high) // 2
        if is_bad_version(middle):
            answer = middle
            high = middle - 1
        else:
            low = middle + 1
    return answer

print(first_bad_version(20, lambda version: version >= 13))
print(first_bad_version(1, lambda version: True))
