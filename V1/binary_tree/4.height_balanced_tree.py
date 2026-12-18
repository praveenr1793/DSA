"""Height Balanced Tree
Asked In: CiscoIntuit
For this problem, a height-balanced binary tree is defined as: a binary tree in which the left and right subtrees of every node differ in height by no more than 1.

Example:

Given the following tree [3,9,20,null,null,15,7]:
     3
   /   \
  9     20
        /  \
      15    7
Return true
Problem level: Easy"""


class Node:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


"""Solution1: Using just find_height method"""


def find_height(root):
    if root is None:
        return 0
    left = find_height(root.left)
    right = find_height(root.right)

    if left is False or right is False:
        return False

    if abs(left - right) > 1:
        print("Not balanced")
        return False

    return max(left, right) + 1


"""Solution2: Using just findHeight & isTreeBalanced method"""


def findHeight(root):
    if root is None:
        return 0
    left = findHeight(root.left)
    right = findHeight(root.right)

    return max(left, right) + 1


def isTreeBalanced(root):
    if not root:
        return True
    left = isTreeBalanced(root.left)
    right = isTreeBalanced(root.right)

    lheight = findHeight(root.left)
    rheight = findHeight(root.right)

    return True if abs(lheight - rheight) <= 1 and left and right else False


root = Node(2)
root.left = Node(3)
root.right = Node(4)
root.left.left = Node(5)
root.left.right = Node(6)
root.left.left.left = Node(9)

root = Node(2)
root.left = Node(3)
root.right = Node(4)
root.left.left = Node(5)
root.left.left.left = Node(6)
root.left.left.left.left = Node(9)

print(find_height(root))
print(isTreeBalanced(root))

#             2
#         3       4
#     5       6
# 9

#                 2
#             3       4
#         5
#     6
# 9
