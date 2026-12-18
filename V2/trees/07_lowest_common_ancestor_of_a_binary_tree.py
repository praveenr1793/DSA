"""Lowest Common Ancestor of a Binary Tree

Given a binary tree and two distinct nodes `p` and `q` that belong to it,
return the deepest node whose subtree includes both targets. A node is
part of its own subtree.

Process the tree bottom-up. The first node that joins both targets is
their lowest common ancestor. Compare node identity so repeated values
are handled correctly.
Time O(n) expected. Extra space O(h) for a tree of height h.

>>> p, q = TreeNode(2), TreeNode(2)
>>> root = TreeNode(1, p, q)
>>> lowest_common_ancestor(root, p, q) is root
True
>>> lowest_common_ancestor(root, root, q) is root
True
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


def lowest_common_ancestor(
    root: TreeNode | None, p: TreeNode, q: TreeNode
) -> TreeNode | None:
    target_found: dict[TreeNode, bool] = {}

    for node in postorder_nodes(root):
        left_found = target_found.pop(node.left) if node.left is not None else False
        right_found = target_found.pop(node.right) if node.right is not None else False
        is_target = node is p or node is q

        if left_found and right_found:
            return node
        if is_target and (left_found or right_found):
            return node

        target_found[node] = is_target or left_found or right_found

    return None
