# Given two integer array, Sort first array based on the Order of second array in Time and Space Complexity O(n) Asked in : Amazon, Flipkart, Uber


def customSort(first, second):
    mapp = {}
    for num in first:
        mapp.setdefault(num, 0)
        mapp[num] += 1

    i=0
    for num in second:
        while mapp.get(num, 0):
            first[i]=num
            i += 1
            mapp[num] -= 1

    result = []
    for num in sorted(mapp):
        while mapp.get(num, 0):
            result.append(num)
            mapp[num] -= 1

    for num in result:
        first[i] = num
        i += 1
    # Practise Yourself :  Write your code Here
    return first


if __name__ == "__main__":
    first = [5, 8, 9, 3, 5, 7, 1, 3, 4, 9, 3, 5, 1, 8, 4]
    second = [3, 5, 7, 2]

    customSort(first, second)
    print("After sorting the list is:", first)
