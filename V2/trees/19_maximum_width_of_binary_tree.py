"""Maximum Width of Binary Tree

Given a binary tree, return the maximum width of any level. Count every
position from the leftmost node to the rightmost node on that level,
including empty positions between them. An empty tree has width zero.
The answer fits in a signed 32-bit integer.

Use complete-binary-tree positions during level order traversal. Subtract
the first position on each level before computing the next level's positions.
Time O(n). Extra space O(w) for the most actual nodes on a level.

>>> left = TreeNode(3, TreeNode(5), TreeNode(3))
>>> root = TreeNode(1, left, TreeNode(2, None, TreeNode(9)))
>>> width_of_binary_tree(root)
4
>>> width_of_binary_tree(None)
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


def width_of_binary_tree(root: TreeNode | None) -> int:
    if root is None:
        return 0

    widest = 0
    level = [(root, 0)]
    while level:
        first_position = level[0][1]
        width = level[-1][1] - first_position + 1
        widest = max(widest, width)

        next_level = []
        for node, position in level:
            child_base = 2 * (position - first_position)
            if node.left is not None:
                next_level.append((node.left, child_base))
            if node.right is not None:
                next_level.append((node.right, child_base + 1))
        level = next_level

    return widest
