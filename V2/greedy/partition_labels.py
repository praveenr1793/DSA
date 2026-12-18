"""Partition Labels

Split a string of lowercase English letters into as many contiguous parts
as possible. All occurrences of a letter must stay in the same part. Return
the length of each part in order from left to right.

Record the last index of each letter. Extend the current part to include
every occurrence of each letter you encounter. Cut as soon as you reach the
required end, leaving the most room for additional parts.
Time O(n). Extra space O(1) for the fixed lowercase alphabet, excluding output.

>>> partition_labels('cadacbbef')
[5, 2, 1, 1]
>>> partition_labels('abca')
[4]
"""


def partition_labels(s: str) -> list[int]:
    last_index = {letter: index for index, letter in enumerate(s)}
    lengths = []
    part_start = 0
    part_end = 0

    for index, letter in enumerate(s):
        part_end = max(part_end, last_index[letter])
        if index == part_end:
            lengths.append(part_end - part_start + 1)
            part_start = index + 1

    return lengths

print(partition_labels('cadacbbef'))
print(partition_labels('abca'))
