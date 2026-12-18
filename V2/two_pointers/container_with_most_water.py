"""Container With Most Water

Given a list of at least two nonnegative heights, place a vertical line of
height `height[i]` at each index `i`. Choose two lines to form the walls of
a container with the horizontal axis as its base. The water it holds is the
distance between the lines times the shorter height. Return the maximum
amount of water any pair can hold.

Start at maximum width. Move the shorter wall because it limits the height.
Moving the taller wall would only narrow the container at that height.
Time O(n). Extra space O(1).

>>> max_area([4, 1, 1, 4])
12
>>> max_area([2, 8])
2
"""


def max_area(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        best = max(best, (right - left) * min(height[left], height[right]))
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best
