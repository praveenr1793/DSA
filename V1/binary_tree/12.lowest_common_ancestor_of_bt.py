"""Lowest Common Ancestor of BT
Asked In: IntuitThoughtworksAricent
Given a binary tree, find the lowest common ancestor (LCA) of two given nodes in the tree Let T be a rooted tree. The lowest common ancestor between two nodes n1 and n2 is defined as the lowest node in T that has both n1 and n2 as descendants

Example:

 input:
           3
        /   \
       5        1
      /  \ 
     6      2
For the above tree, the LCA of nodes 5 and 1 is 3
Problem level: Easy"""


import unittest


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


# ok for all test cases required


def function(root, n1, n2):
    # Write your code here
    if not root:
        return None

    if root.key in (n1, n2):
        return root.key

    left = function(root.left, n1, n2)
    right = function(root.right, n1, n2)

    if left and right:
        return root.key

    return left if left else right


root = Node(3)
root.left = Node(4)
root.right = Node(5)
root.left.left = Node(6)
root.left.right = Node(7)
root.right.left = Node(8)
root.right.right = Node(9)
actual = function(root, 4, 9)
print(actual)
expected = 3
