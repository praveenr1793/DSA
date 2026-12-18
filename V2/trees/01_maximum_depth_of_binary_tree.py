"""Maximum Depth of Binary Tree

Given the root of a binary tree, return the largest number of nodes on a
path from the root to a leaf. An empty tree has depth zero.

Run depth-first search with a stack of nodes and their depths.
Time O(n). Extra space O(h) for a tree of height h.

>>> max_depth(TreeNode(1, TreeNode(2, TreeNode(3)), TreeNode(4)))
3
>>> max_depth(None)
0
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


def max_depth(root: TreeNode | None) -> int:
    if root is None:
        return 0

    deepest = 0
    stack = [(root, 1)]
    while stack:
        node, depth = stack.pop()
        deepest = max(deepest, depth)

        if node.right is not None:
            stack.append((node.right, depth + 1))
        if node.left is not None:
            stack.append((node.left, depth + 1))

    return deepest
