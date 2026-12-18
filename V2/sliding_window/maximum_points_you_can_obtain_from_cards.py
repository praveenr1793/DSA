"""Maximum Points You Can Obtain from Cards

Given a row of cards whose point values are in `card_points`, take exactly
`k` cards. Each move takes the leftmost or rightmost remaining card. Return
the maximum total points you can earn. Assume `1 <= k <= len(card_points)`.

Start by taking k cards from the left. Try each other split by trading one
chosen left card for one right card.
Time O(k). Extra space O(1).

>>> max_score([8, 1, 1, 9], 2)
17
>>> max_score([2, 4, 6], 3)
12
"""


def max_score(card_points: list[int], k: int) -> int:
    current_score = sum(card_points[index] for index in range(k))
    best_score = current_score

    for cards_from_right in range(1, k + 1):
        left_index = k - cards_from_right
        right_index = len(card_points) - cards_from_right
        current_score += card_points[right_index] - card_points[left_index]
        best_score = max(best_score, current_score)

    return best_score
