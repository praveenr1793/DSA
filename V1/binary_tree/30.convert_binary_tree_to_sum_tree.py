"""Convert a Binary Tree to Sum Tree
Asked In: FlipkartGoogleFacebook
Given a Binary Tree, Convert this to a tree where each node contains the sum of the left and right sub trees in the original tree. The values of leaf nodes are changed to 0.

Example:

For example, the following tree
                  10
               /      \
             -2        6
           /   \      /  \ 
         8     -4    7    5
Output :
             20(4-2+12+6)
               /      \
         4(8-4)      12(7+5)
           /   \      /  \ 
         0      0    0    0
Problem level: Medium"""


class newNode:
    def __init__(self, data):
        self.left = None
        self.right = None
        self.data = data


def convertSumTree(node):
    # Write your Code here
    if not node:
        return 0

    left = convertSumTree(node.left)
    right = convertSumTree(node.right)

    data = node.data
    node.data = left + right

    return data + node.data


def Inorder(node):
    # Write your code here
    # This function will return the actual
    res = []

    def tree(node):
        if not node:
            return
        tree(node.left)
        res.append(node.data)
        tree(node.right)

    tree(node)
    return res


root = newNode(10)
root.left = newNode(-3)
root.right = newNode(4)
root.left.left = newNode(9)
root.left.right = newNode(-4)
root.right.left = newNode(6)
root.right.right = newNode(5)
resultRoot = convertSumTree(root)
expected = [0, 5, 0, 17, 0, 11, 0]
print(Inorder(root))


root = newNode(10)
root.left = newNode(-2)
root.right = newNode(6)
root.left.left = newNode(8)
root.left.right = newNode(-4)
root.right.left = newNode(7)
root.right.right = newNode(5)
resultRoot = convertSumTree(root)
expected = [0, 4, 0, 20, 0, 12, 0]
print(Inorder(root))
