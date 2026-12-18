"""Valid Anagram

Given strings s and t, return True if rearranging every character of s can
produce t. The two strings must contain the same characters with the same
number of occurrences of each.

Count characters in the first string, then consume those counts in the second.
A hash map also supports Unicode characters.
Time O(n + m) expected. Extra space O(u) for distinct characters.

>>> is_anagram('silent', 'listen')
True
>>> is_anagram('aab', 'abb')
False
"""

def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    counts: dict[str, int] = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1

    for char in t:
        remaining = counts.get(char, 0)
        if remaining == 0:
            return False
        counts[char] = remaining - 1
    return True
