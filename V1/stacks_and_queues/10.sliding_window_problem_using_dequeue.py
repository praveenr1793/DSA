"""Sliding Window Problem using deque Data Structure
Asked In: Google,Facebook,DE-Shaw
Given an array and an integer K, find the maximum for each and every contiguous subarray of size k Asked-in: Google,Facebook,DE-Shaw

Example:

Input: arrays= [1,3,-1,-3,5,3,6,7], and k = 3
Output: [3,3,5,5,6,7]
Explanation:

Window position                Max
---------------               -----
[1  3  -1] -3  5  3  6  7       3
 1 [3  -1  -3] 5  3  6  7       3
 1  3 [-1  -3  5] 3  6  7       5
 1  3  -1 [-3  5  3] 6  7       5
 1  3  -1  -3 [5  3  6] 7       6
 1  3  -1  -3  5 [3  6  7]      7
Problem level: Hard"""

from collections import deque


def max_from_sliding_window(array, window):
    Q = []  # alternatively use deque()
    N = len(array)
    output = []

    for i in range(window):
        while Q and Q[-1] < array[i]:
            Q.pop()
        Q.append(i)

    for i in range(window, N):
        output.append(array[Q[0]])

        while Q[0] <= i - window:
            Q.pop(0)  # use Q.popleft() if you initialised Q = deque()

        while Q and Q[-1] < array[i]:
            Q.pop()
        Q.append(i)
    output.append(array[Q[0]])
    return output


array = [1, 3, -1, -3, 5, 3, 6, 7]
window = 3
output = max_from_sliding_window(array, window)
print(output)


array = [1, 3, 6]
window = 3
output = max_from_sliding_window(array, window)
print(output)