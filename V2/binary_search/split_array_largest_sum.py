"""Split Array Largest Sum

Split an array of nonnegative integers into exactly k nonempty contiguous
parts, where 1 <= k <= len(nums). For each split, take the largest of its
part sums. Return the minimum possible value of that largest sum.

Binary-search the smallest allowed subarray sum. Greedily fill each segment
to minimize the number of segments under a given limit. With nonnegative
values, a feasible split using fewer than k segments can be refined to k.
Time O(n log(R + 1)) for R = sum(nums) - max(nums) + 1. Extra space O(1).

>>> split_array([6, 1, 3, 4], 2)
7
>>> split_array([0, 0, 0], 2)
0
>>> split_array([4, 2, 9], 3)
9
"""


def split_array(nums: list[int], k: int) -> int:
    low, high = max(nums), sum(nums)
    while low <= high: # <=
        limit = (low + high) // 2
        segments, running_sum = 1, 0
        for num in nums:
            if running_sum + num > limit:
                segments += 1
                running_sum = 0
            running_sum += num

        if segments <= k:
            high = limit -1 # limit - 1
        else:
            low = limit + 1
    return low

print(split_array([6, 1, 3, 4], 2))
print(split_array([0, 0, 0], 2))
print(split_array([4, 2, 9], 3))
