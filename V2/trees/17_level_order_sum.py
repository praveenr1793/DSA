"""Level Order Sum

Given the root of a binary tree, return a list of sums, with one sum per
level ordered from the root downward. Each sum includes every node on that
level. An empty tree gives an empty list.

Add the values in the current level while gathering its children.
Time O(n). Extra space O(w) for the most nodes on a level, excluding output.

>>> left = TreeNode(3, None, TreeNode(2, TreeNode(8)))
>>> root = TreeNode(1, left, TreeNode(4, TreeNode(7)))
>>> level_order_sum(root)
[1, 7, 9, 8]
>>> level_order_sum(None)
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


def level_order_sum(root: TreeNode | None) -> list[int]:
    if root is None:
        return []

    sums = []
    level = [root]
    while level:
        total = 0
        next_level = []
        for node in level:
            total += node.val
            if node.left is not None:
                next_level.append(node.left)
            if node.right is not None:
                next_level.append(node.right)

        sums.append(total)
        level = next_level

    return sums
