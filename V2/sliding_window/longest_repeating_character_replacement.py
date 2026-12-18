"""Longest Repeating Character Replacement

Given a string `s` of uppercase English letters and a nonnegative integer
`k`, you may replace up to `k` characters with any uppercase English letter.
Return the maximum length of a contiguous substring that can be made up of
one repeated letter.

To make a window uniform, keep its most frequent letter and replace the rest.
Expand the window to the right and shrink it from the left while it requires
more than `k` replacements. Record the length once the window fits the budget.
Each boundary moves at most n times, and finding the maximum checks at most
26 counts. Time O(n). Extra space O(1) for the fixed uppercase alphabet.

>>> character_replacement('AAABBC', 1)
4
>>> character_replacement('BAAC', 0)
2
"""


def character_replacement(s: str, k: int) -> int:
    window_counts: dict[str, int] = {}
    left = 0
    longest_length = 0

    for right, character in enumerate(s):
        window_counts[character] = window_counts.get(character, 0) + 1

        # Window size minus its largest count gives the replacements needed.
        while right - left + 1 - max(window_counts.values()) > k:
            outgoing_character = s[left]
            window_counts[outgoing_character] -= 1
            left += 1

        window_length = right - left + 1
        longest_length = max(longest_length, window_length)

    return longest_length


def character_replacement_running_max(s: str, k: int) -> int:
    """Find the longest length using the highest frequency seen so far.

    Time O(n). Extra space O(1) for the fixed uppercase alphabet.
    """
    window_counts: dict[str, int] = {}
    left = 0
    highest_frequency = 0
    longest_length = 0

    for right, character in enumerate(s):
        window_counts[character] = window_counts.get(character, 0) + 1
        highest_frequency = max(highest_frequency, window_counts[character])

        # One added character can exceed the size bound by at most one.
        if right - left + 1 - highest_frequency > k:
            window_counts[s[left]] -= 1
            left += 1

        # At the same frequency, a window that starts shrinking cannot grow.
        longest_length = max(longest_length, right - left + 1)

    return longest_length
