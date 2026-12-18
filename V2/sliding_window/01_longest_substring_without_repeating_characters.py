"""Longest Substring Without Repeating Characters

Given a string `s`, return the length of its longest contiguous substring
in which every character appears at most once. Return 0 for an empty string.

Use each character's last index to jump the left boundary past a duplicate.
Time O(n) expected. Extra space O(u) for distinct characters.

>>> length_of_longest_substring('abba')
2
>>> length_of_longest_substring('dvdf')
3
>>> length_of_longest_substring('')
0
"""


def length_of_longest_substring(s: str) -> int:
    last_index: dict[str, int] = {}
    left = 0
    longest_length = 0

    for right, character in enumerate(s):

        if character in last_index:
            previous_index = last_index.get(character, -1)
            if previous_index >= left:
                left = previous_index + 1

        last_index[character] = right
        window_length = right - left + 1
        longest_length = max(longest_length, window_length)

    return longest_length
