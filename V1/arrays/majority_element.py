"""LeetCode 169. Majority Element

Return the integer that occurs more than half the time in nums.
The input is guaranteed to contain a majority element.

Constraints
    nums contains 1 to 50,000 integers between -10**9 and 10**9 inclusive.

Examples
    majority_element([3, 2, 3]) returns 3.
    majority_element([2, 2, 1, 1, 1, 2, 2]) returns 2.
"""


def majority_element(nums: list[int]) -> int:
    """Find the guaranteed majority using Boyer–Moore majority voting."""
    candidate = nums[0]
    vote_count = 0

    for num in nums:
        # Start a new candidate when all previous votes have been canceled.
        if vote_count == 0:
            candidate = num

        if num == candidate:
            vote_count += 1
        else:
            vote_count -= 1

    # The guaranteed majority survives cancellation of pairs of different values.
    return candidate


# O(n) time and O(1) extra space.
if __name__ == "__main__":
    print(majority_element([3, 2, 3]))
    print(majority_element([2, 2, 1, 1, 1, 2, 2]))
