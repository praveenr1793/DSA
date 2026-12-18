"""Construct Binary Tree from Preorder and Inorder Traversal

Given the preorder and inorder traversals of a binary tree with distinct
values, reconstruct the tree and return its root. The traversals describe
the same tree. Preorder visits the root first, and inorder visits the root
between the left and right subtrees.

Create nodes in preorder. The stack holds ancestors whose inorder visit
is pending. When its top matches the next inorder value, that node's left
subtree is complete. Pop completed ancestors before attaching a right child.
Time O(n). Extra space O(h) excluding the constructed tree.

>>> root = build_tree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
>>> root.val, root.left.val, root.right.val, root.right.left.val
(3, 9, 20, 15)
>>> build_tree([], []) is None
True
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


def build_tree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    if not preorder:
        return None

    root = TreeNode(preorder[0])
    stack = [root]
    inorder_index = 0

    for preorder_index in range(1, len(preorder)):
        child = TreeNode(preorder[preorder_index])
        parent = stack[-1]

        if parent.val != inorder[inorder_index]:
            parent.left = child
        else:
            while stack and stack[-1].val == inorder[inorder_index]:
                parent = stack.pop()
                inorder_index += 1
            parent.right = child

        stack.append(child)

    return root
