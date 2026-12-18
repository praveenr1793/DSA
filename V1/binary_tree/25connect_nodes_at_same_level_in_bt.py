"""Connect Nodes at Same level in a Binary Tree
Asked In: FlipkartUberOLA
Algorithm to Connect all the nodes in same level of a binary tree in Constant Space and O(n) Time Compelxity Asked in : Flipkart, Uber, OLA

Example:

[O(n) time complexity where n is the number of nodes in the binary tree and traversing the binary tree of all nodes] 
Input :
                 1
	      /      \
             2         3
            /  \      /  \
           7    6    5     4
Output
                 1
	      /    \
             2  ->   3
            /      /   \
           7->  65 ->  4

Hint1: Start Traversing from right most node and populating right pointer 
Problem level: Medium

"""


class Node:
    def __init__(self, data, left=None, right=None, next=None):
        self.data = data
        self.left = left
        self.right = right
        self.next = next


def next_available_element(root):
    while root:
        if root.left:
            return root.left
        elif root.right:
            return root.right
        root = root.next
    return None


def linkNodes(root):
    if not root or (not root.left and not root.right):
        return

    if root.left and root.left:
        root.left.next = root.right
        if root.next:
            root.right.next = next_available_element(root.next)

    elif root.left or root.right and root.next:
        if root.left:
            root.left.next = next_available_element(root.next)
        else:
            root.right.next = next_available_element(root.next)

    linkNodes(root.right)
    linkNodes(root.left)


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
root.right.right = Node(6)
root.left.left.right = Node(7)
root.right.right.left = Node(8)

# link nodes at the same level
linkNodes(root)

def printList(head):
 
    while head:
        print(head.data, end=" -> ")
        head = head.next
 
    print("None")

node = root
while node:
    # print current level
    printList(node)

    # find leftmost node of the next level
    if node.left:
        node = node.left
    elif node.right:
        node = node.right
    else: node = next_available_element(node.next)