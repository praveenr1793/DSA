"""Diameter of Binary Tree

Given the root of a binary tree, return the number of edges on the longest
path between any two nodes. The path may pass through any node in the tree.
An empty tree or a single node has diameter zero.

Process children before their parents. At each node, the sum of the two
child heights is the length of the longest path through that node.
Time O(n) expected. Extra space O(h) for a tree of height h.

>>> root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
>>> diameter_of_binary_tree(root)
3
>>> diameter_of_binary_tree(TreeNode(1))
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


def diameter_of_binary_tree(root: TreeNode | None) -> int:
    heights: dict[TreeNode, int] = {}
    longest_path = 0

    for node in postorder_nodes(root):
        # A child height is only needed until its parent has been processed.
        left_height = heights.pop(node.left) if node.left is not None else 0
        right_height = heights.pop(node.right) if node.right is not None else 0
        longest_path = max(longest_path, left_height + right_height)
        heights[node] = 1 + max(left_height, right_height)

    return longest_path
