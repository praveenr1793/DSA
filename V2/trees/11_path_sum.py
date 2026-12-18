"""Path Sum

Given a binary tree and an integer `target_sum`, return whether any path
from the root to a leaf has values that add up to `target_sum`. A leaf has
no children. Node values can be negative. An empty tree has no paths.

Carry the remaining sum along each path and check it at the leaf.
Time O(n). Extra space O(h) for a tree of height h.

>>> root = TreeNode(5, TreeNode(-2), TreeNode(3))
>>> has_path_sum(root, 3)
True
>>> has_path_sum(root, 5)
False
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


def has_path_sum(root: TreeNode | None, target_sum: int) -> bool:
    if root is None:
        return False

    stack = [(root, target_sum)]
    while stack:
        node, remaining = stack.pop()
        remaining -= node.val

        if node.left is None and node.right is None and remaining == 0:
            return True

        if node.right is not None:
            stack.append((node.right, remaining))
        if node.left is not None:
            stack.append((node.left, remaining))

    return False
