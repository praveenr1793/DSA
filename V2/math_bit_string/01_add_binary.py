"""Add Binary

Add bits from right to left and carry a one when needed. Collect the answer
backwards so each bit can be appended in constant amortized time.
Time and space O(max(n, m)) including the output buffer.

>>> add_binary('111', '1')
'1000'
>>> add_binary('1001', '11')
'1100'
>>> add_binary('0', '0')
'0'
"""


def add_binary(a: str, b: str) -> str:
    left, right = len(a) - 1, len(b) - 1
    carry = 0
    bits = []
    while left >= 0 or right >= 0 or carry:
        total = carry
        if left >= 0:
            total += int(a[left])
            left -= 1
        if right >= 0:
            total += int(b[right])
            right -= 1
        carry, bit = divmod(total, 2)
        bits.append(str(bit))
    bits.reverse()
    return "".join(bits)
