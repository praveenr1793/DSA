"""Path Sum II

Given a binary tree and an integer `target_sum`, return all root-to-leaf
paths whose values add up to `target_sum`. Represent each path by its values
from the root to the leaf. An empty tree has no paths.

Use an explicit DFS stack to add a node on entry and remove it on exit.
Copy the current path only when it reaches a leaf with the required sum.
Time O(n + L), where L is the total length of the returned paths. Extra
space O(h) for a tree of height h, excluding the output.

>>> root = TreeNode(1, TreeNode(2, TreeNode(3)), TreeNode(5))
>>> path_sum(root, 6)
[[1, 2, 3], [1, 5]]
>>> path_sum(root, 1)
[]
"""

from __future__ import annotations


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: TreeNode | None = None,
        right: TreeNode | None = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


def path_sum(root: TreeNode | None, target_sum: int) -> list[list[int]]:
    if root is None:
        return []

    matches = []
    path = []
    stack = [(root, target_sum, False)]

    while stack:
        node, remaining, leaving = stack.pop()
        if leaving:
            path.pop()
            continue

        path.append(node.val)
        remaining -= node.val
        if node.left is None and node.right is None and remaining == 0:
            matches.append(path.copy())

        stack.append((node, remaining, True))
        if node.right is not None:
            stack.append((node.right, remaining, False))
        if node.left is not None:
            stack.append((node.left, remaining, False))

    return matches
