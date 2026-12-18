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


# O(n + m) worst-case time and O(1) space for lowercase English letters.
if __name__ == "__main__":
    print(can_construct("a", "b"))
    print(can_construct("aa", "ab"))
    print(can_construct("aa", "aab"))
