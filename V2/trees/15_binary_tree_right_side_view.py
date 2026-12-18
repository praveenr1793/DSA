"""Binary Tree Right Side View

Given the root of a binary tree, return the values visible from its right
side, one per level from top to bottom. At each level, the visible value
belongs to the rightmost node present. An empty tree gives an empty list.

Visit levels in order, building each next level from left to right.
Time O(n). Extra space O(w) for the most nodes on a level, excluding output.

>>> root = TreeNode(1, TreeNode(2, None, TreeNode(5)), TreeNode(3))
>>> right_side_view(root)
[1, 3, 5]
>>> right_side_view(None)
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


def right_side_view(root: TreeNode | None) -> list[int]:
    if root is None:
        return []

    visible = []
    level = [root]
    while level:
        visible.append(level[-1].val)

        next_level = []
        for node in level:
            if node.left is not None:
                next_level.append(node.left)
            if node.right is not None:
                next_level.append(node.right)
        level = next_level

    return visible
