# Given a set of array numbers (without duplicates) and a target number (target), find all unique combinations in the array where the numbers sum to target. The same repeated number may be chosen from array unlimited number of times. Note: All numbers (including target) will be positive integers. The solution set must not contain duplicate combinations.

# Combinational Sum
# Asked In: YahooMorgan Stanley

output = []


def combination(target, list, sum, res):
    if sum > target:
        return

    if sum == target:
        output.append(sorted(res))
        return

    else:
        for i in range(len(list)):
            res.append(list[i])
            combination(target, list, sum + list[i], res)
            res.pop()


def combination_sum(target, list):
    sum = 0
    result = []
    combination(target, list, sum, result)


list = [1, 2, 3]
target = 4
list = [2, 3, 6, 7, 8]
target = 10
combination_sum(target, list)

# for unique lists
print({tuple(lis) for lis in output})
