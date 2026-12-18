"""Jump Game II

You start at index 0 of a nonempty array nums of nonnegative integers. From
index i, you may jump forward by at most nums[i] positions. Return the minimum
number of jumps needed to reach the last index, which is always reachable.

left is the farthest index reachable with the jumps already counted.
As you scan up to left, right tracks how far one more jump can take you.
When you reach left, count one jump and move the boundary to right.

For [3, 1, 2, 0, 4], one jump from index 0 can reach indices 1 through 3.
From index 2, one more jump reaches index 4, so the answer is 2.
Time O(n). Extra space O(1).

>>> jump([3, 1, 2, 0, 4])
2
>>> jump([1, 1, 1, 1])
3
>>> jump([0])
0
"""


def jump(nums: list[int]) -> int:
    last_index = len(nums) - 1
    jumps = 0
    left = 0
    right = 0

    for index in range(last_index):
        right = max(right, index + nums[index])

        # Every position in this range has been checked. Move to the next one.
        if index == left:
            jumps += 1
            left = right

            if left >= last_index:
                break

    return jumps
