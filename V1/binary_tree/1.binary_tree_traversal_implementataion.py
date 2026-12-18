"""Binary Tree Traversal Implementation
Asked In:
Traversal scheme is core Concept of BT. Almost all the problems of Binary tree involves the complete understanding of traversal process.

Example:

Problem level: Medium"""


class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


def printInorder(root):
    if not root:
        return

    printInorder(root.left)
    print(root.val)
    printInorder(root.right)
    return None


def printPostorder(root):
    if not root:
        return
    printPostorder(root.left)
    printPostorder(root.right)
    print(root.val)
    return None


def printPreorder(root):
    if not root:
        return
    print(root.val)
    printPreorder(root.left)
    printPreorder(root.right)
    return None


def printInorder(root):
    if root:
        printInorder(root.left)
        print(root.val),
        printInorder(root.right)


def printPostorder(root):
    if root:
        printPostorder(root.left)
        printPostorder(root.right)
        print(root.val),


def printPreorder(root):
    if root:
        print(root.val),
        printPreorder(root.left)
        printPreorder(root.right)


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

printPreorder(root)

printInorder(root)

printPostorder(root)
