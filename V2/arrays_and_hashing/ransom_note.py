"""Ransom Note

Given two lowercase strings, ransom_note and magazine, determine whether you
can build the note from the magazine's letters. You may rearrange the letters
and use each magazine character at most once.

Count the letters the note still needs, then scan the magazine. Return as soon
as every required letter has been found.
Worst-case time O(n + m) for note length n and magazine length m.
Extra space O(1) for the fixed lowercase alphabet.

>>> can_construct('aba', 'baca')
True
>>> can_construct('aaa', 'aabb')
False
"""


def can_construct(ransom_note: str, magazine: str) -> bool:
    """Return whether the magazine supplies every letter needed for the note."""
    if len(ransom_note) > len(magazine):
        return False
    if not ransom_note:
        return True

    needed: dict[str, int] = {}
    for letter in ransom_note:
        needed[letter] = needed.get(letter, 0) + 1

    for letter in magazine:
        count = needed.get(letter, 0)
        if count == 0:
            continue
        if count > 1:
            needed[letter] = count - 1
        else:
            del needed[letter]
            if not needed:
                return True

    return False
