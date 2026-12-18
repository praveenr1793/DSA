"""Spiral Order of Binary Tree
Asked In: AdobeJ P MorganFlipkart
Given a binary tree, print its nodes level by level in spiral order in Time and Space Complexity O(n) Asked in : Adobe, J P Morgan, Flipkart

Example:

[Spiral Order means  all nodes present at level 1 should be printed first from left to right, followed by nodes of level 2 right to left, followed by nodes of level 3 from left to right and so on]
[Space O(n) due to the use stack] 

Input :             1
	          /     \
                2        3
              /  \      /  \
             7    6    5    4
Output : 1 2 3 4 5 6 7
Problem level: Medium"""


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def printSpiralOrder(root):
    # Practise Yourself :  Write your code Here
    stack1 = []
    stack2 = []
    result = []
    stack1.append(root)

    while stack1 or stack2:
        while stack1:
            tnode = stack1.pop()
            if tnode.right:
                stack2.append(tnode.right)
            if tnode.left:
                stack2.append(tnode.left)
            result.append(tnode.data)

        while stack2:
            tnode = stack2.pop()
            if tnode.left:
                stack1.append(tnode.left)
            if tnode.right:
                stack1.append(tnode.right)
            result.append(tnode.data)
    return result


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(7)
root.left.right = Node(6)
root.right.left = Node(5)
root.right.right = Node(4)
result = printSpiralOrder(root)
print(result)
