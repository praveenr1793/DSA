"""Kth Smallest Element in a BST

Given the root of a binary search tree and an integer `k` between one and
the number of nodes, return the value in position `k` when the values are
ordered from smallest to largest.

Inorder traversal visits BST values in sorted order. Stop at the kth node.
Time O(h + k). Extra space O(h) for a tree of height h.

>>> root = TreeNode(5, TreeNode(3, TreeNode(1), TreeNode(4)), TreeNode(6))
>>> kth_smallest(root, 3)
4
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


def kth_smallest(root: TreeNode | None, k: int) -> int:
    stack: list[TreeNode] = []
    node = root

    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.left

        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val

        node = node.right

    raise ValueError("k must be between one and the number of nodes")
