"""Reverse Words in a String
Asked In: VmwareSamsungJ P Morgan
Given an input string, reverse the string word by word

Example:

Input: "the sky is blue"
Output: "blue is the sky the"
Hint: Like LIFO operation, think of reversing the string and individual words 
Problem level: Medium"""


def reverse(array, low, high):
    while low < high:
        array[low], array[high] = array[high], array[low]
        low += 1
        high -= 1


def reverse_words(array):
    if not array:
        print("empty string")
        return

    low = high = 0
    for ch in array:
        if ch == " ":
            reverse(array, low, high-1)
            high += 1
            low = high

        else:
            high += 1

    reverse(array, low, high-1)
    reverse(array, 0, len(array)-1)

    return "".join(array)


string = "the sky is blue"
reverse_string = reverse_words(list(string))
print(reverse_string)
