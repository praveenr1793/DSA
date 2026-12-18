"""Find right node of the given Key
Asked In: IntuitAmazonWalmartLabs
Given a Binary tree and a key in the binary tree, find the node right to the given key. If there is no node on right side, then return NULL. Expected time complexity is O(n) where n is the number of nodes in the given binary tree

Example:

                  10
               /      \
             2         6
           /   \         \ 
         8      4          5
Input : 2
Output: 6
Problem level: Medium"""


class Node:
    def __init__(self, data=None, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


target_level = -1


def findRightNode(root, value, level):
    # Write Your Code Here
    if not root:
        return

    global target_level

    if target_level >= 0 and target_level == level:
        return root.data

    if root.data == value:
        target_level = level
        return

    left = findRightNode(root.left, value, level+1)
    right = findRightNode(root.right, value, level+1)
    return left if left else right


# ok for all test cases required

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
root.right.left = Node(6)
root.right.left.left = Node(7)
root.right.left.right = Node(8)
actual = findRightNode(root, 5, 0)
expected = 6

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
root.right.left = Node(6)
root.right.left.left = Node(7)
root.right.left.right = Node(8)
actual = findRightNode(root, 2,0)
expected = 3
print(actual)
