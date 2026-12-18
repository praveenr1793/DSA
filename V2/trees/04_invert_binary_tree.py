"""Invert Binary Tree

Given the root of a binary tree, mirror the tree by swapping the left and
right children of every node. Modify the tree in place and return its root.
An empty tree stays empty.

Use a stack to visit every node and swap its children once.
Time O(n). Extra space O(h) for a tree of height h.

>>> root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
>>> inverted = invert_tree(root)
>>> inverted is root, root.left.val, root.right.val, root.right.right.val
(True, 3, 2, 4)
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


def invert_tree(root: TreeNode | None) -> TreeNode | None:
    if root is None:
        return None

    stack = [root]
    while stack:
        node = stack.pop()
        node.left, node.right = node.right, node.left

        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)

    return root
