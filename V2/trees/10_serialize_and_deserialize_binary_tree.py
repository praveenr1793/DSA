"""Serialize and Deserialize Binary Tree

Implement a codec that converts a binary tree to a string and reconstructs
the same values and shape from that string. Preserve empty child positions
so that a left child and a right child can be distinguished.

Write values in preorder, using `#` for each empty child. During decoding,
keep a stack of nodes with child positions still to fill.
Each operation takes O(n) time. Token lists use O(n) space, and traversal
stacks use O(h) space for a tree of height h.

>>> codec = Codec()
>>> data = codec.serialize(TreeNode(1, None, TreeNode(-2)))
>>> data
'1,#,-2,#,#'
>>> rebuilt = codec.deserialize(data)
>>> rebuilt.left is None, rebuilt.right.val
(True, -2)
>>> codec.deserialize(codec.serialize(None)) is None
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


class Codec:
    def serialize(self, root: TreeNode | None) -> str:
        tokens = []
        stack = [root]

        while stack:
            node = stack.pop()
            if node is None:
                tokens.append("#")
                continue

            tokens.append(str(node.val))
            stack.append(node.right)
            stack.append(node.left)

        return ",".join(tokens)

    def deserialize(self, data: str) -> TreeNode | None:
        tokens = iter(data.split(","))
        first_token = next(tokens)
        if first_token == "#":
            return None

        root = TreeNode(int(first_token))
        stack = [(root, False)]

        for token in tokens:
            parent, left_filled = stack.pop()
            child = None if token == "#" else TreeNode(int(token))

            if left_filled:
                parent.right = child
            else:
                parent.left = child
                stack.append((parent, True))

            if child is not None:
                stack.append((child, False))

        return root
