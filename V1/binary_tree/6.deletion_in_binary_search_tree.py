"""Deletion in Binary Search Tree
Asked In: YahooFacebookGoogle
Given a root node reference of a BST and a key, delete the node with the given key in the BST. Return the root node reference (possibly updated) of the BST. Basically, the deletion can be divided into two stages: Search for a node to remove. If the node is found, delete the node

Example:

root = [5,3,6,2,4,null,7]
key = 3

    5
   / \
  3   6
 / \   \
2   4   7

The given key to delete is 3. So we find the node with value 3 and delete it.
One valid answer is [5,4,6,2,null,null,7], shown in the following BST.

    5
   / \
  4   6
 /     \
2       7

Another valid answer is [5,2,6,null,4,null,7].
Problem level: Hard"""


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(node, key):
    if node is None:
        return Node(key)

    if key < node.key:
        node.left = insert(node.left, key)
    else:
        node.right = insert(node.right, key)

    return node


def inorder(root):
    if root:
        inorder(root.left)
        print(root.key)
        inorder(root.right)


def findInorderSuccessor(node):
    # Write your code here
    while node.left:
        node = node.left

    return node


def Delete(root, key):
    # Write your code here
    if not root:
        return root

    if key < root.key:
        root.left = Delete(root.left, key)
        # return root

    elif key > root.key:
        root.right = Delete(root.right, key)
        # return root

    else:
        if root.left is None and root.right is None:
            del root
            return None

        elif root.left is None:
            temp = root
            root = root.right
            del temp
            # return root

        elif root.right is None:
            temp = root
            root = root.left
            del temp
            # return root

        else:
            temp = findInorderSuccessor(
                root.right
            )  # smallest in right branch or imeadiate large no
            root.key = temp.key
            root.right = Delete(root.right, temp.key)
            # return root
    return root


root = None
root = insert(root, 50)
root = insert(root, 30)
root = insert(root, 20)
root = insert(root, 40)
root = insert(root, 70)
root = insert(root, 60)
root = insert(root, 80)

print("Inorder traversal of the given tree")
inorder(root)

print("Delete 20")
root = Delete(root, 20)
print("Inorder traversal of the modified tree")
inorder(root)

print("Delete 30")
root = Delete(root, 30)
print("Inorder traversal of the modified tree")
inorder(root)

print("Delete 50")
root = Delete(root, 50)
print("Inorder traversal of the modified tree")
inorder(root)
