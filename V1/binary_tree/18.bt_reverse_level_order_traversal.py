"""Binary Tree Reverse Level Order Traversal
Asked In: Sap LabsCisco
Algorithm to print Binary Tree nodes level by level in reverse order. It means all the nodes at the last level should be printed first followed by the nodes of second last level and so on in Time Complexity O(n) and Space Complexity O(n) and Asked in: Sap Labs, Cisco

Example:

[Time Complexity : O(n) for traversing the nodes of Binary Tree of n nodes] 
[Space Complexity ; O(n) ,Operations on Queue + Stack together is 2*O(N) ~ O(N)]
Problem level: Medium"""

from collections import deque


# Data structure to store a Binary Tree node
class Node:
    def __init__(self, key=None, left=None, right=None):
        self.key = key
        self.left = left
        self.right = right


# Function to print reverse level order traversal of given binary tree
def LevelOrderTraversal(root):
    # Practise Yourself :  Write your code Here
    result = []
    queue = deque()
    queue.append(root)

    while queue:
        node = queue.popleft()
        result.append(node.key)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return result


def reverseLevelOrderTraversal(root):
    queue = deque()
    stack = []
    result = []

    queue.append(root)

    while queue:
        node = queue.popleft()
        if node.right:
            queue.append(node.right)
        if node.left:
            queue.append(node.left)

        stack.append(node)
    
    while stack:
        result.append(stack.pop().key)
    return result


root = None
root = Node(1)
root.left = Node(2)
root.right = Node(3)
print(LevelOrderTraversal(root))
print(reverseLevelOrderTraversal(root))
