"""Check whether Binary Tree is Binary Search Tree
Asked In: AmazonMicrosoftVmware
Given a binary tree, determine if it is a valid binary search tree (BST). Assume a BST is defined as follows: The left subtree of a node contains only nodes with keys less than the node's key. The right subtree of a node contains only nodes with keys greater than the node's key. Both the left and right subtrees must also be binary search trees

Example:

Example 1:
    2
   / \
  1   3
Input: [2,1,3]
Output: true
Problem level: Medium"""


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def function(root, min, max):
    if not root:
        return True
    # ok for all test cases required
    if min < root.data  < max:
        left = function(root.left, min, root.data - 1)
        right = function(root.right, root.data + 1, max)
        if left and right:
            return True

    return False


def isBST(root):
    return function(root, float("-inf"), float("inf"))


root = Node(12)
root.left = Node(4)
root.right = Node(25)
root.left.left = Node(2)
root.left.right = Node(9)
root.right.left = Node(16)
root.right.right = Node(32)

expected = True
print(isBST(root))


#logic:
    #                               -inf < root.data < inf
    # -inf < root.left.data < root.data-1           root.data+1 < root.right.data < inf