# Given an array  of n integers and an integer target, Find if there elements a, b, c, and d in integers present in array  such that a + b + c + d = target. Find unique quadruplets in the array which gives the sum of target Asked in : WalmartLabsOLAGoogle


# ALGORITHM
# find all combination (pair) of numbers and calc i+j
# if sum -i+j (other half which is k+l) in dict keys()
#       check if all i,j,k,l are unique -
#             if yes thats the solution
#         else just add i+j as key to dict
# else just add i+j to dict (keep appending)

def find_unique_quadruplets(array, sum):
    n = len(array)
    result = []

    hash_map = {}
    for i in range (0, n-1):
        for j in range(i+1, n):

            key = sum - array[i] + array[j] # k+l
            if key in hash_map: # check if other half which is k+l is in dict keys() already
                for pair in hash_map[key]: # there can be more than one pair

                    x, y = pair
                    if i!=x and j!=y: # check if all i,j,k,l are unique
                        quadruplets = [array[i], array[j], array[x], array[y]]
                        print(f"Found the quadruplets: {quadruplets}")
                        result.append(quadruplets)

            hash_map.setdefault(array[i] + array[j], []).append((i,j))

    return result


if __name__ == "__main__":
    array = [1, 5, 1, 0, 6, 0]
    sum = 7
    res = find_unique_quadruplets(array, sum)
    print(f"Here are the overall results: {res}")