"""Find largest Subtree in BST
Asked In: AdobeJ P Morgan
Given a binary tree, find the largest subtree which is a Binary Search Tree (BST), where the largest means subtree with the largest number of nodes in it.

Example:

Input: 
      5
    /  \
   2      4
 /  \
1    3
Output: 3 
The following subtree is the 
maximum size BST subtree 
   2  
 /  \
1    3
Problem level: Hard
"""


import unittest


class Node:
    # ok for all test cases required
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def largestBSTBT(root):
    # Write your code here
    if not root:
        return [0, float("inf"), float("-inf"), True]  # size, min,max,is_BST----IMP

    if not root.left and not root.right:
        return [1, root.data, root.data, True]  # size, min,max,is_BST

    left = largestBSTBT(root.left)
    right = largestBSTBT(root.right)

    root_size = left[0] + right[0] + 1
    if left[3] and right[3] and left[2] < root.data and root.data < right[1]:
        root_min = min(left[1], min(root.data, right[1]))  # ---IMP
        root_max = max(right[2], max(root.data, left[2]))  # ----IMP
        print(root_min, root_max)
        return [root_size, root_min, root_max, True]

    node_details = left if left[3] else right
    return [node_details[0], node_details[1], node_details[2], True]


root = Node(60)
root.left = Node(65)
root.right = Node(70)
root.left.left = Node(50)
actual = largestBSTBT(root)
expected = 2
print(actual)

root = Node(5)
root.left = Node(2)
root.right = Node(4)
root.left.left = Node(1)
root.left.right = Node(3)
actual = largestBSTBT(root)
expected = 3
print(actual)

#         60
#     65      70
# 50
