"""Balanced Binary Tree

Given the root of a binary tree, return whether it is height-balanced.
For every node, its left and right subtree heights may differ by at most
one. An empty tree is balanced.

Compute subtree heights bottom-up and stop at the first unbalanced node.
Time O(n) expected. Extra space O(h) for a tree of height h.

>>> is_balanced(TreeNode(1, TreeNode(2), TreeNode(3)))
True
>>> is_balanced(TreeNode(1, TreeNode(2, TreeNode(3))))
False
"""

from __future__ import annotations

from typing import Iterator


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


def postorder_nodes(root: TreeNode | None) -> Iterator[TreeNode]:
    """Yield each node after its children using O(height) stack space."""
    if root is None:
        return

    stack = [(root, False)]
    while stack:
        node, children_visited = stack.pop()
        if children_visited:
            yield node
            continue

        stack.append((node, True))
        if node.right is not None:
            stack.append((node.right, False))
        if node.left is not None:
            stack.append((node.left, False))


def is_balanced(root: TreeNode | None) -> bool:
    heights: dict[TreeNode, int] = {}

    for node in postorder_nodes(root):
        left_height = heights.pop(node.left) if node.left is not None else 0
        right_height = heights.pop(node.right) if node.right is not None else 0
        if abs(left_height - right_height) > 1:
            return False

        heights[node] = 1 + max(left_height, right_height)

    return True
