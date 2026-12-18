"""Binary Tree Zigzag Level Order Traversal

Given the root of a binary tree, return its values grouped by level from
top to bottom. Read the root level left to right, the next level right to
left, and keep alternating. An empty tree gives an empty list.

Build each level in left-to-right order and reverse every other level's
values before adding them to the answer.
Time O(n). Extra space O(w) for the most nodes on a level, excluding output.

>>> root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
>>> zigzag_level_order(root)
[[3], [20, 9], [15, 7]]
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


def zigzag_level_order(root: TreeNode | None) -> list[list[int]]:
    if root is None:
        return []

    levels = []
    level = [root]
    reverse_level = False

    while level:
        values = []
        next_level = []
        for node in level:
            values.append(node.val)
            if node.left is not None:
                next_level.append(node.left)
            if node.right is not None:
                next_level.append(node.right)

        if reverse_level:
            values.reverse()
        levels.append(values)
        reverse_level = not reverse_level
        level = next_level

    return levels
