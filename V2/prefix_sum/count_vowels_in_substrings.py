"""Count Vowels in Substrings

Given a string `word` and a list of queries, return the number of vowels in
the substring specified by each query. Each query `[left, right]` uses
zero-based indices and includes both endpoints. The vowels are `a`, `e`,
`i`, `o`, and `u`. Return the counts in the same order as the queries.

`prefix_counts` has one entry per character. `prefix_counts[i]` counts the
vowels from index `0` through `i`. For each inclusive query `[left, right]`,
start with `prefix_counts[right]` and subtract `prefix_counts[left - 1]`
when `left > 0`. When `left == 0`, the count through `right` is the answer.
Time O(n + q) for n characters and q queries. Extra space O(n) excluding output.

>>> count_vowels('audio', [[0, 1], [2, 2], [2, 4]])
[2, 0, 2]
>>> count_vowels('rhythm', [[0, 5]])
[0]
"""


def count_vowels(word: str, queries: list[list[int]]) -> list[int]:
    vowels = {"a", "e", "i", "o", "u"}

    prefix_counts = [0] * len(word)
    vowel_count = 0
    for index, character in enumerate(word):
        if character in vowels:
            vowel_count += 1
        prefix_counts[index] = vowel_count

    counts = []
    for left, right in queries:
        vowels_before_left = prefix_counts[left - 1] if left > 0 else 0
        vowels_through_right = prefix_counts[right]
        counts.append(vowels_through_right - vowels_before_left)

    return counts
