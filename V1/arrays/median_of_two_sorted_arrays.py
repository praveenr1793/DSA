"""LeetCode 4. Median of Two Sorted Arrays

Given two arrays sorted in ascending order, find the median of their
combined values in logarithmic time. The median is the middle value for
an odd total length and the average of the two middle values for an even one.

Constraints
    Each array contains at most 1,000 integers between -1,000,000 and 1,000,000.
    At least one array is nonempty.

Examples
    find_median_sorted_arrays([1, 3], [2]) returns 2.0.
    find_median_sorted_arrays([1, 2], [3, 4]) returns 2.5.
"""


def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    """Binary-search for a partition of the combined sorted values."""
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    total = len(nums1) + len(nums2)
    left_size = (total + 1) // 2
    low = 0
    high = len(nums1)

    while low <= high:
        # Each cut is the number of values taken from that array's left end.
        cut1 = (low + high) // 2
        cut2 = left_size - cut1

        # An empty side places no limit on the values across the cut.
        left1 = nums1[cut1 - 1] if cut1 > 0 else float("-inf")
        right1 = nums1[cut1] if cut1 < len(nums1) else float("inf")
        left2 = nums2[cut2 - 1] if cut2 > 0 else float("-inf")
        right2 = nums2[cut2] if cut2 < len(nums2) else float("inf")

        if left1 > right2:
            high = cut1 - 1
        elif left2 > right1:
            low = cut1 + 1
        else:
            # All values on the left are at most all values on the right.
            left_middle = max(left1, left2)
            if total % 2 == 1:
                return float(left_middle)

            right_middle = min(right1, right2)
            return (left_middle + right_middle) / 2

    raise ValueError("Could not find a valid partition of the sorted arrays.")


# O(log(min(m, n) + 1)) search time and O(1) extra space.
if __name__ == "__main__":
    print(find_median_sorted_arrays([1, 3], [2]))
    print(find_median_sorted_arrays([1, 2], [3, 4]))
