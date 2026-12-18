"""LeetCode 238. Product of Array Except Self

For each index, return the product of the numbers at all other indices.
The solution must run in linear time without division.

Constraints
    nums contains 2 to 100,000 integers between -30 and 30 inclusive.
    Every prefix product, suffix product, and output value fits in a
    signed 32-bit integer.

Examples
    product_except_self([1, 2, 3, 4]) returns [24, 12, 8, 6].
    product_except_self([-1, 1, 0, -3, 3]) returns [0, 0, 9, 0, 0].
"""


def product_except_self(nums: list[int]) -> list[int]:
    """Multiply the products to the left and right of each index."""
    result = [1] * len(nums)

    # Store the product of all numbers to the left of each index.
    left_product = 1
    for index, num in enumerate(nums):
        result[index] = left_product
        left_product *= num
    # print(result, left_product)
    # Multiply by the product of all numbers to the right of each index.
    right_product = 1
    for index in range(len(nums) - 1, -1, -1):
        result[index] *= right_product
        right_product *= nums[index]

    return result


# O(n) time and O(1) extra space excluding the output list.
if __name__ == "__main__":
    print(product_except_self([1, 2, 3, 4]))
    print(product_except_self([-1, 1, 0, -3, 3]))

"""
hint:
[1, 2, 3, 4]
[--1--, 1, 2, 6]  # left products
[24, 12, 4, --1--]  # right products
[24, 12, 8, 6]  # final result

"""
