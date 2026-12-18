# Finds the minimum valid substring using a sliding window.
def min_window(s: str, t: str) -> str:
    n = len(s)
    m = len(t)

    # A valid window cannot exist in these cases.
    if n == 0 or m == 0 or n < m:
        return ""

    need = [0] * 128
    window = [0] * 128

    # Store how many copies of each character are required.
    for ch in t:
        need[ord(ch)] += 1

    left = 0
    matched = 0
    min_length = float("inf")
    start_index = -1

    # Expand the right boundary across the complete string.
    for right in range(n):
        current = ord(s[right])
        window[current] += 1

        # Count the new character only if a required copy is satisfied.
        if (
            need[current] > 0
            and window[current] <= need[current]
        ):
            matched += 1

        # Shrink while every required character is still satisfied.
        while matched == m:
            current_length = right - left + 1

            # Keep the smallest valid window found so far.
            if current_length < min_length:
                min_length = current_length
                start_index = left

            left_char = ord(s[left])
            window[left_char] -= 1

            # Losing a required copy makes the window invalid.
            if (
                need[left_char] > 0
                and window[left_char] < need[left_char]
            ):
                matched -= 1

            left += 1

    # No window contained every required character.
    if start_index == -1:
        return ""

    return s[
        start_index:start_index + min_length
    ]


if __name__ == "__main__":
    s = "ADOBECODEBANC"
    t = "ABC"

    print(min_window(s, t))
