"""Diameter of Binary tree
Asked In: FlipkartAmazonMicrosoftFacebookIntuitBroadcom
The diameter of a binary tree is the length of the longest path between any two nodes in a tree. Find diameter of tree in Time Complexity O(n) Asked in : Flipkart, Amazon, Microsoft, Facebook, Intuit, Broadcom

Example:

[Time Complexity : O(n), since we must visit each node]
[Space Complexity O(log n), if a balanced tree, O(n) otherwise. Space complexity is due to recursion]
Input:
                 1
	      /     \
             2         3
            /       /   \
           7      6        4
		/   \        \      
              17     9          8
                        \
                          19
Output: 8 
Problem level: Medium

"""


# Data structure to store a Binary Tree node
class Node:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def getBTDiameter(root, max_dia):
    # Practise Yourself :  Write your code Here
    if not root:
        return 0

    left_dist = getBTDiameter(root.left, max_dia)
    right_dist = getBTDiameter(root.right, max_dia)

    dia = left_dist + right_dist + 1

    max_dia[0] = max(max_dia[0], dia)

    return max(left_dist, right_dist) + 1


max_dia = [0]

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
getBTDiameter(root, max_dia)
expected = 4
print(max_dia)

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.right = Node(4)
root.right.left = Node(5)
root.right.right = Node(6)
root.right.left.left = Node(7)
root.right.left.right = Node(8)
actual = getBTDiameter(root, max_dia)
expected = 6
print(max_dia)


"""Alternate solution"""
def findDiameter(root, diameter):
  # base case: tree is empty
	if root is None:
		return 0, diameter
	# get heights of left and right subtrees
	left_height, diameter = findDiameter(root.left, diameter)
	right_height, diameter = findDiameter(root.right, diameter)
  # calculate diameter "through" the current node
	max_diameter = left_height + right_height + 1
	# Update Maximum Diameter (Note that diameter "excluding" the current
	# node in subtree rooted at current node is already updated as we're
	# doing postorder traversal)
	diameter = max(diameter, max_diameter)
	# important - return height of subtree rooted at current node
	return max(left_height, right_height) + 1, diameter


def getBTDiameter(root):

	diameter = 0
	return findDiameter(root, diameter)[1]