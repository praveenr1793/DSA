"""Binary Tree Tilt

Given a binary tree, the tilt of a node is the absolute difference between
the sum of its left subtree and the sum of its right subtree. Empty subtrees
have sum zero. Return the sum of the tilts of all nodes.

A postorder traversal computes both subtree sums before visiting the parent.
Time O(n) expected. Extra space O(h) for a tree of height h.

>>> find_tilt(TreeNode(4, TreeNode(2, TreeNode(3)), TreeNode(9)))
7
>>> find_tilt(None)
0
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


def find_tilt(root: TreeNode | None) -> int:
    subtree_sums: dict[TreeNode, int] = {}
    total_tilt = 0

    for node in postorder_nodes(root):
        left_sum = subtree_sums.pop(node.left) if node.left is not None else 0
        right_sum = subtree_sums.pop(node.right) if node.right is not None else 0
        total_tilt += abs(left_sum - right_sum)
        subtree_sums[node] = node.val + left_sum + right_sum

    return total_tilt
