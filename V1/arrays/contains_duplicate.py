def contains_duplicate(nums: list[int]) -> bool:
    """Return whether any integer appears more than once."""
    seen: set[int] = set()

    for num in nums:
        if num in seen:
            return True
        seen.add(num)

    return False


# Expected O(n) time and O(n) auxiliary space in the worst case.
if __name__ == "__main__":
    print(contains_duplicate([1, 2, 3, 1]))
    print(contains_duplicate([1, 2, 3, 4]))
