"""Longest Univalue Path

Given a binary tree, return the greatest number of edges in a path whose
nodes all have the same value. Its endpoints can be anywhere in the tree.
An empty tree or a single node has a longest univalue path of length zero.

Process nodes bottom-up. Combine matching paths from both children for
the best path through a node. Pass only the longer branch to its parent.
Time O(n) expected. Extra space O(h) for a tree of height h.

>>> root = TreeNode(1, TreeNode(1, TreeNode(1)), TreeNode(1, TreeNode(2)))
>>> longest_univalue_path(root)
3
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


def longest_univalue_path(root: TreeNode | None) -> int:
    downward_paths: dict[TreeNode, int] = {}
    longest_path = 0

    for node in postorder_nodes(root):
        left_length = 0
        if node.left is not None:
            child_length = downward_paths.pop(node.left)
            if node.left.val == node.val:
                left_length = child_length + 1

        right_length = 0
        if node.right is not None:
            child_length = downward_paths.pop(node.right)
            if node.right.val == node.val:
                right_length = child_length + 1

        longest_path = max(longest_path, left_length + right_length)
        downward_paths[node] = max(left_length, right_length)

    return longest_path
