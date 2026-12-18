# Write an efficient algorithm to convert a given number into words. Asked in : Oracle,Amazon,Microsoft
# Time:  O(logn), n is the value of the integer
# Space: O(1)
#
# Convert a non-negative integer to its english words representation.
# Given input is guaranteed to be less than 2^31 - 1.
#
# For example,
# 123 -> "One Hundred Twenty Three"
# 12345 -> "Twelve Thousand Three Hundred Forty Five"
# 1234567 -> "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
#
# Hint:
#
# 1. Did you see a pattern in dividing the number into chunk of words?
# For example, 123 and 123000.
#
# 2. Group the number by thousands (3 digits). You can write a helper
# function that takes a number less than 1000 and convert just that chunk to words.
#
# 3. There are many edge cases. What are some good test cases?
# Does your code work with input such as 0? Or 1000010?
# (middle chunk is zero and should not be printed out)
#


class solution:
    def __init__(self):
        self.lookup = {
            0: "Zero",
            1: "One",
            2: "Two",
            3: "Three",
            4: "Four",
            5: "Five",
            6: "Six",
            7: "Seven",
            8: "Eight",
            9: "Nine",
            10: "Ten",
            11: "Eleven",
            12: "Twelve",
            13: "Thirteen",
            14: "Fourteen",
            15: "Fifteen",
            16: "Sixteen",
            17: "Seventeen",
            18: "Eighteen",
            19: "Nineteen",
            20: "Twenty",
            30: "Thirty",
            40: "Forty",
            50: "Fifty",
            60: "Sixty",
            70: "Seventy",
            80: "Eighty",
            90: "Ninety",
        }

        self.unit = ["", "Thousand", "Million", "Billion", "Trillion"]
        self.result = []

    def numberToWords(self, num):
        i = 0
        while num:
            if num % 1000:
                print(f"right {num%1000}")
                self.result.append(self.three_digits_to_words(num % 1000, self.unit[i]))
            num //= 1000
            i += 1
            print(f"left{num}")
        print(" ".join(self.result[::-1]))

    def three_digits_to_words(self, val, unit):
        res = []
        left_digit = val // 100
        right_digit = val % 100
        if left_digit:
            res = [f"{self.lookup[left_digit]} Hundred"]
        if right_digit:
            res.append(self.two_digits_to_words(right_digit))
        if unit != "":
            res.append(unit)
        return " ".join(res)

    def two_digits_to_words(self, val):

        if val in self.lookup:
            return self.lookup[val]
        return self.lookup[(val // 10) * 10] + " " + self.lookup[val % 10]


solution().numberToWords(500000000000000)
