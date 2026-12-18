"""Vertical sum of Binary Tree
Asked In: FacebookOLAMyntra
Binary tree is given and you need find vertical sum of the nodes that are in same vertical line in Time and Space Complexity O(n) Asked in : Facebook, OLA, Myntra

Example:

[Space Complexity O(n) due to the use of HashMap] 
Input : 
      1
    /   \
  2       3
 /     /    \
4   5  6     7
4, 2, 12, 3 and 7

Hint: Think of Doubly Linked List with vertical distance
Problem level: Medium

"""

"""Approach 1: is to use hashmap. But as DLL is space efficient we ll use it in approach 2."""

"""Approach 2"""
# Data Structure to store a binary tree node
class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


# Data Structure to store a doubly linked list node
class LisTreeNode:
    def __init__(self, data, prev, next):
        self.data = data
        self.prev = prev
        self.next = next


# Function to print the vertical sum stored in given doubly linked list
def printList(mid):
    result = []
    # find the head mode
    while mid and mid.prev:
        mid = mid.prev

    # start with the head node
    head = mid
    while head:
        result.append(head.data)
        head = head.next

    return result


def updateDLL(root, head):
    head.data += root.data

    if root.left:
        if not head.prev:
            head.prev = LisTreeNode(0, None, head)

        updateDLL(root.left, head.prev)

    if root.right:
        if not head.next:
            head.next = LisTreeNode(0, head, None)

        updateDLL(root.right, head.next)


# Function to find and print the vertical sum of given binary tree
def verticalSum(root):
    head = LisTreeNode(0, None, None)

    updateDLL(root, head)
    # Practise Yourself :  Write your code Here

    return printList(head)


root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.right.left = TreeNode(5)
root.right.right = TreeNode(6)
root.right.left.left = TreeNode(7)
root.right.left.right = TreeNode(8)
actual = verticalSum(root)
print(actual)
expected = [9, 6, 11, 6]

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.left = TreeNode(6)
root.right.right = TreeNode(7)
actual = verticalSum(root)
print(actual)
expected = [4, 2, 12, 3, 7] 

"""Approach 1"""
map = {}
def verticalSum(root, hdist):
    if not root:
        return

    verticalSum(root.left, hdist-1)

    if hdist in map:
        map[hdist] += root.data
    else: map[hdist] = root.data

    verticalSum(root.right, hdist +1)

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.right.left = TreeNode(5)
root.right.right = TreeNode(6)
root.right.left.left = TreeNode(7)
root.right.left.right = TreeNode(8)
verticalSum(root, 0)
print(map.values())
expected = [9, 6, 11, 6]

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.left = TreeNode(6)
root.right.right = TreeNode(7)
verticalSum(root,0)
print(map.values())
expected = [4, 2, 12, 3, 7] 