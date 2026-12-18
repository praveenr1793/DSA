"""Lowest Common Ancestor of a Binary Search Tree

Given a BST with distinct values and two nodes `p` and `q` in that tree,
return their lowest common ancestor. A node can be its own ancestor.

Follow the BST ordering while both target values are on the same side.
The first node between the two target values, inclusive, is the answer.
Time O(h). Extra space O(1).

>>> p, q = TreeNode(2), TreeNode(8)
>>> root = TreeNode(6, p, q)
>>> lowest_common_ancestor(root, p, q) is root
True
>>> lowest_common_ancestor(root, root, p) is root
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


def lowest_common_ancestor(
    root: TreeNode | None, p: TreeNode, q: TreeNode
) -> TreeNode | None:
    lower = min(p.val, q.val)
    upper = max(p.val, q.val)
    node = root

    while node is not None:
        if node.val > upper:
            node = node.left
        elif node.val < lower:
            node = node.right
        else:
            return node

    return None
