"""Find All Nodes Distance K in Binary Tree
Asked In: GoogleAmazonFacebook
This is a bit complex problem from previous problem. Now you need print all the nodes k distance from any random node in the tree in Time Complexity O(n) and Space Complexity O(n) Asked in : Google, Amazon, Facebook

Example:

Input :

                 [1]
	      /       \
            [2]        [3]
          /    \      /    \
         [7]    [6]  [5]   [4]
		/              \
              [17]             [8]

Given Node: 2  K (Distance) = 2
Output:
3, 17 
Problem level: Hard"""


class Node:
    # A constructor to create a new node
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Prints all nodes at distance k from a given target node
# The k distant nodes may be upward or downward. This function
# returns distance of root from target node, it returns -1
# if target node is not present in tree rooted with root


def findNode_DistanceDown(root, k):
    if not root:
        return

    if k == 0:
        print(root.data)
        return

    findNode_DistanceDown(root.left, k - 1)
    findNode_DistanceDown(root.right, k - 1)


def printNodes(root, target, k):
    # Practise Yourself :  Write your code Here

    if not root:
        return None

    if root == target:
        findNode_DistanceDown(root, k)
        return 1

    left = printNodes(root.left, target, k)
    if left:
        if left == k:
            print(root.data)
        else:  # k - left - 1 --> bc its Down(root.right, k) not Down(root, k)
            findNode_DistanceDown(root.right, k - left - 1)
        return 1 + left
    right = printNodes(root.right, target, k)

    if right:
        if right == k:
            print(root.data)
        else:  # k - left - 1 --> bc its Down(root.right, k) not Down(root, k)
            findNode_DistanceDown(root.left, k - right - 1)
        return 1 + right

    return None


root = Node(20)
root.left = Node(8)
root.right = Node(22)
root.left.left = Node(4)
root.left.right = Node(12)
root.left.right.left = Node(10)
root.left.right.right = Node(14)
target = root.left.right
printNodes(root, target, 2)
