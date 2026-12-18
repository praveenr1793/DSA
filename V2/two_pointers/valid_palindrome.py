"""Valid Palindrome

Given a string `s` of printable ASCII characters, consider only its letters
and digits and compare letters without regard to case. Return `True` if the
result reads the same forward and backward, and `False` otherwise. An empty
result is a palindrome.

Compare from both ends, ignoring punctuation and case.
Time O(n). Extra space O(1).

>>> is_palindrome('No lemon, no melon!')
True
>>> is_palindrome('0P')
False
>>> is_palindrome('.,')
True
"""


def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
        elif not s[right].isalnum():
            right -= 1
        else:
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
    return True
