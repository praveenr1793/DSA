"""LeetCode 409. Longest Palindrome

Return the maximum length of a palindrome you can build by rearranging
letters from s. Each occurrence can be used once. Uppercase and lowercase
letters are distinct.

Constraints
    s contains 1 to 2,000 English letters.

Examples
    longest_palindrome("abccccdd") returns 7, as in "dccaccd".
    longest_palindrome("a") returns 1.
    longest_palindrome("Aa") returns 1.
"""


def longest_palindrome(s: str) -> int:
    """Count matching pairs and leave room for one center letter."""
    unpaired_letters: set[str] = set()
    length = 0

    for letter in s:
        if letter in unpaired_letters:
            unpaired_letters.remove(letter)
            length += 2
        else:
            unpaired_letters.add(letter)
        print(unpaired_letters, length)

    # One leftover letter can go in the center.
    if unpaired_letters:
        length += 1

    return length


# O(n) time and O(1) extra space for the 52-letter alphabet.
if __name__ == "__main__":
    print(longest_palindrome("abccccdd"))
    # print(longest_palindrome("a"))
    # print(longest_palindrome("Aa"))
