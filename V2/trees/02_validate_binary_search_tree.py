"""Validate Binary Search Tree

Given the root of a binary tree, return whether it is a valid BST. Every
value in a node's left subtree must be strictly smaller than its value,
and every value in its right subtree must be strictly larger.

Traverse in order and check that the values are strictly increasing.
Time O(n). Extra space O(h) for a tree of height h.

>>> is_valid_bst(TreeNode(2, TreeNode(1), TreeNode(3)))
True
>>> is_valid_bst(TreeNode(5, TreeNode(1), TreeNode(7, TreeNode(4))))
False
>>> is_valid_bst(TreeNode(2, TreeNode(2)))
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


def is_valid_bst(root: TreeNode | None) -> bool:
    stack: list[TreeNode] = []
    node = root
    previous_value: int | None = None

    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.left

        node = stack.pop()
        if previous_value is not None and node.val <= previous_value:
            return False

        previous_value = node.val
        node = node.right

    return True
