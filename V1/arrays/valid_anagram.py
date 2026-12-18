def is_anagram(s: str, t: str) -> bool:
    """Return whether both strings contain the same characters with the same counts."""
    if len(s) != len(t):
        return False

    counts = {}

    for char in s:
        counts[char] = counts.get(char, 0) + 1

    for char in t:
        if  counts.get(char, 0) == 0:
            return False
        counts[char] -= 1

    # Equal lengths mean every count is exhausted if every match succeeds.
    return True


# Time O(n), where n is the common length. Space O(k) for k distinct characters.
if __name__ == "__main__":
    print(is_anagram("anagram", "nagaram"))
