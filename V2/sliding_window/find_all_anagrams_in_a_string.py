"""Find All Anagrams in a String

Given a string `s` and a non-empty pattern `p` of lowercase English letters,
return the zero-based starting indices of all substrings of `s` that are
anagrams of `p`. Each matching substring contains each letter exactly as
many times as `p` does. Return the indices in increasing order, or an empty
list if there are no matches.

Count the pattern's letters and slide a window of length `len(p)` over `s`.
Compare the frequency dictionaries once the window reaches the pattern's
length. Remove keys when their window counts reach zero.
Time O(n + m) and extra space O(1) for the fixed lowercase alphabet,
excluding the output.

The alternative `find_anagrams_matched_counts` avoids dictionary comparisons
by counting how many distinct target characters have enough occurrences.
It takes O(n + m) expected time for any alphabet and O(u) extra space for
the u distinct characters in `p`, excluding the output.

>>> find_anagrams('baba', 'ab')
[0, 1, 2]
>>> find_anagrams('xy', 'xyz')
[]
"""


def find_anagrams(s: str, p: str) -> list[int]:
    window_size = len(p)
    if not p or window_size > len(s):
        return []

    pattern_counts: dict[str, int] = {}
    window_counts: dict[str, int] = {}
    for character in p:
        pattern_counts[character] = pattern_counts.get(character, 0) + 1

    start_indices = []
    left = 0
    for right, character in enumerate(s):
        window_counts[character] = window_counts.get(character, 0) + 1

        if right - left + 1 == window_size:
            # Evaluate the full window before sliding it forward.
            if window_counts == pattern_counts:
                start_indices.append(left)

            outgoing_character = s[left]
            window_counts[outgoing_character] -= 1
            if window_counts[outgoing_character] == 0:
                del window_counts[outgoing_character]
            left += 1

    return start_indices


def find_anagrams(s: str, p: str) -> list[int]:
    if len(s) < len(p):
        return []

    need = [0] * 26
    window = [0] * 26

    for char in p:
        need[ord(char) - ord("a")] += 1

    result = []
    left = 0
    window_size = len(p)

    for right in range(len(s)):
        # 1. Expand window: add right character
        window[ord(s[right]) - ord("a")] += 1

        # 2. Check if window has reached the target size
        if right - left + 1 == window_size:
            if window == need:
                result.append(left)

            # 3. Shrink window: remove left character and slide forward
            window[ord(s[left]) - ord("a")] -= 1
            left += 1

    return result
