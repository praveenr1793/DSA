"""Product of Array Except Self

Given an integer array nums, return an array whose entry at index i is the
product of every input element except nums[i]. Solve it in linear time
without division.

Store each prefix product in the output, then multiply by the suffix product.
Time O(n). Extra space O(1) excluding the output. No division is used.

>>> product_except_self([2, 3, 4])
[12, 8, 6]
>>> product_except_self([0, -2, 3])
[-6, 0, 0]
"""


def product_except_self(nums: list[int]) -> list[int]:
    result = [1] * len(nums)
    prefix = 1
    for index, num in enumerate(nums):
        result[index] = prefix
        prefix *= num

    suffix = 1
    for index in range(len(nums) - 1, -1, -1):
        result[index] *= suffix
        suffix *= nums[index]
    return result
