def twoSum(nums: list[int], target: int) -> list[int]:
    seen = {}  # number -> index

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i


print(twoSum([1,2,3,4,5], 6))
