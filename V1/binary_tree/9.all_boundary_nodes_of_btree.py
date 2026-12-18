"""Print all the boundary nodes of Binary Tree
Asked In: FlipkartOLAInMobi
Print all the boundary nodes in the binary tree.Boundary includes left boundary, leaves, and right boundary in anti clockwise direction in O(n) Time Complexity Asked in : Flipkart, OLA, InMobi

Example:

[O(n) : One complete traversal for leaves and two traversals upto depth of binary tree for left and right boundary]
Input:
                 1
	      /     \
             2        3
           /       /   \
         7       6       4
		/  \	   \
              17     9      8
Output: 1 2 7 17 9  8 4 3
Problem level: Medium"""


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# function to print leaf nodes of a Binary Tree

# Function to do boundary traversal of a given binary tree
boundary = []


def print_right_extreme_nodes(root):
    # if not root:
    #     return
    if root.right:
        print_right_extreme_nodes(root.right)
        boundary.append(root.data)
    elif root.left:
        print_right_extreme_nodes(root.left)
        boundary.append(root.data)


def print_left_extreme_nodes(root):
    # if not root:
    #     return
    if root.left:
        boundary.append(root.data)
        print_left_extreme_nodes(root.left)
    elif root.right:
        boundary.append(root.data)
        print_left_extreme_nodes(root.right)


def print_leaf_nodes(root):
    if not root.left and not root.right:
        boundary.append(root.data)
        return
    print_leaf_nodes(root.left)
    print_leaf_nodes(root.right)


def printBoundary(root):
    # Practise Yourself :  Write your code Here
    print_right_extreme_nodes(root.right)
    boundary.append(root.data)
    print_left_extreme_nodes(root.left)
    print_leaf_nodes(root)
    print(boundary)




root = Node(3)
root.left = Node(8)
root.right = Node(9)
root.left.left = Node(11)
root.left.right = Node(7)
root.left.right.left = Node(6)
root.left.right.right = Node(12)
root.right.left = Node(8)
root.right.right = Node(3)

printBoundary(root)

# self.assertEqual(actual, expected)

                            #         3
                            #     8           9
                            # 11      7        8   3
                            #     6       12