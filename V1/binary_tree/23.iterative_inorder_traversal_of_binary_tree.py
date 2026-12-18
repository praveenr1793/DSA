"""Iterative Inorder Traversal of Binary Tree
Asked In: MicrosoftFacebookAmazon
Given a binary tree, return the Iterative inorder traversal of its nodes' values.

Example:

Input: [1,null,2,3]
   1
    \
     2
    /
   3
Output: [1,3,2]
Problem level: Hard"""


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# ok for all test cases required
def inOrder1(root):
    # Write your code here
    curr = root
    result = []
    stack = []

    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left

        curr = stack.pop()
        result.append(curr.data)

        curr = curr.right
    return result


def inOrder2(root): #test
    if not root:
        return
    inOrder2(root.left)
    print(root.data, end=", ")
    inOrder2(root.right)


root = Node(6)
root.left = Node(4)
root.right = Node(10)
root.left.right = Node(5)
root.right.right = Node(12)
root.right.left = Node(8)
actual = inOrder1(root)

inOrder2(root)
expected = [4, 5, 6, 8, 10, 12]

print(actual)
