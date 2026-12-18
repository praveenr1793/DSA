"""Iterative Preorder Traversal of Binary Tree
Asked In: FlipkartVerizon
Given a binary tree, return the Iterative  preorder traversal of its nodes' values

Example:

Input: [1,null,2,3]
   1
    \
     2
    /
   3
Output: [1,2,3]
Problem level: Medium

"""

import unittest


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# ok for all test cases required
def preOrder(root):
    # Write your code here

    stack = []
    stack.append(root)
    result = []
    while stack:
        node = stack.pop()
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
        result.append(node.data)
    return result


root = Node(6)
root.left = Node(4)
root.right = Node(10)
root.left.right = Node(5)
root.right.right = Node(12)
root.right.left = Node(8)
print(preOrder(root))
expected = [6, 4, 5, 10, 8, 12]


root = Node(1)
root.right = Node(2)
root.right.left = Node(3)
print(preOrder(root))
expected = [1, 2, 3]
