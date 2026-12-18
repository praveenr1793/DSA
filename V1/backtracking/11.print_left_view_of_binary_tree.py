"""Print Left View of Binary Tree
Asked In: AmazonEMC2SAP-Labs
Printing the left view of a binary tree involves printing the left-most node, at each level, in the binary tree In Time Complexity O(n) and Space Complexity O(n) Asked in : Amazon, EMC2, SAP-Labs

Example:

[O(n) Time Complexity due  simple traversal of the tree of n Nodes] 
[O(n) Space Complexity due to recursive stack calls]
Input: 
                 1
          /    \
             2       3
           /      /    \
         7       5      4
        /   /
              17       8
Output : 
1,2,7, 17
Hint : Print left node in every Level of BT
Problem level: Medium"""


# Data structure to store a Binary Tree node
class Node:
    def __init__(self, key, left=None, right=None):
        self.key = key
        self.left = left
        self.right = right


# Recursive function to print left view of given binary tree



def printLeftView(root, level, max_level):
    # Write your code here
    if not root:
        return max_level
    if level > max_level:
        print(root.key)
        max_level = level

    max_level = printLeftView(root.left, level+1, max_level)
    max_level = printLeftView(root.right, level+1, max_level)
    return max_level


if __name__ == "__main__":
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.right = Node(4)
    root.right.left = Node(5)
    root.right.right = Node(6)
    root.right.left.left = Node(7)
    root.right.left.right = Node(8)

    printLeftView(root, 0, -1)
