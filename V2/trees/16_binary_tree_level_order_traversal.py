"""Binary Tree Level Order Traversal

Given the root of a binary tree, return a list of levels from top to bottom.
Each level is a list of node values in left-to-right order. An empty tree
gives an empty list.

Collect one level at a time and enqueue its children in a new list.
Time O(n). Extra space O(w) for the most nodes on a level, excluding output.

>>> root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
>>> level_order(root)
[[3], [9, 20], [15, 7]]
>>> level_order(None)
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


def level_order(root: TreeNode | None) -> list[list[int]]:
    if root is None:
        return []

    levels = []
    level = [root]
    while level:
        values = []
        next_level = []
        for node in level:
            values.append(node.val)
            if node.left is not None:
                next_level.append(node.left)
            if node.right is not None:
                next_level.append(node.right)

        levels.append(values)
        level = next_level

    return levels
