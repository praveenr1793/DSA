# Mobile Keypad Problem
# Asked In: Amazon.GoogleUber
# Given a string containing digits from 2-9 inclusive, return all possible letter combinations that the number could represent. A mapping of digit to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.

# Example:
# Input: "23"
# Output: ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"].
# Hint: Think of using recursion by finding all combination


hashmap = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
op = []


def printWordsUtil(number, curr, output, n):
    # Write your code here
    if curr == n:
        op.append("".join(output))
        return

    string = hashmap[number[curr]]

    for ch in string:
        output.append(ch)
        printWordsUtil(number, curr + 1, output, n)
        output.pop()


def printWords(number, n):
    printWordsUtil(number, 0, [], n)
    print(op)


if __name__ == "__main__":
    number = [2, 3, 4]
    number = [2, 3]
    n = len(number)
    printWords(number, n)
