"""Longest Palindrome

Given a string s of uppercase and lowercase English letters, return the
maximum length of a palindrome you can build by rearranging some or all of
its letters. Uppercase and lowercase letters count as different characters.

Remove characters from the unpaired set as soon as a pair forms. Use all
the pairs in the palindrome and at most one leftover as its center.
Time O(n) expected. Extra space O(1) for the fixed alphabet.

>>> longest_palindrome('aaabbc')
5
>>> longest_palindrome('aAbB')
1
"""

def longest_palindrome(s: str) -> int:
    unpaired: set[str] = set()
    for char in s:
        if char in unpaired:
            unpaired.remove(char)
        else:
            unpaired.add(char)

    return len(s) - len(unpaired) + int(bool(unpaired))
