"""String to Integer (atoi)

Skip leading spaces, read one optional sign, and consume ASCII digits up to
the first non-digit. Clamp the result to the signed 32-bit range.
Time O(n). Extra space O(1).

>>> my_atoi('  -0042words')
-42
>>> my_atoi('2147483648')
2147483647
>>> my_atoi('-2147483649')
-2147483648
>>> my_atoi('+-7')
0
"""


def my_atoi(s: str) -> int:
    index = 0
    while index < len(s) and s[index] == " ":
        index += 1

    sign = 1
    if index < len(s) and s[index] in "+-":
        sign = -1 if s[index] == "-" else 1
        index += 1

    limit = 2**31 if sign < 0 else 2**31 - 1
    value = 0
    while index < len(s) and "0" <= s[index] <= "9":
        value = value * 10 + int(s[index])
        if value > limit:
            return sign * limit
        index += 1
    return sign * value
