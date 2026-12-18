"""Print nodes at k distance from root
Asked In: UberFlipkartSamsung
Print all the nodes which are at k distance from the root. Root of the Binary tree and K is given as Input in Time Complexity O(n) Asked in : Uber, Flipkart, Samsung

Example:

[Time Complexity O(N) as we have to traverse the complete tree, N is the number of nodes in a tree]
Input :
                 1
	      /    \
             2       3
            /       /  \
           7      6     5   
		 /	   \ 
               17          8
K(Distance) = 3
Output : 17, 8 
Problem level: Easy"""


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def tree_traversal(root, k, curr, result):
    if not root:
        return

    if k == curr:
        result.append(root.data)
        return

    tree_traversal(root.left, k, curr + 1, result)
    tree_traversal(root.right, k, curr + 1, result)


def findNode_DistanceDown(root, k, result):
    tree_traversal(root, k, 0, result)


root = Node(1)
root.left = Node(2)
root.right = Node(10)
root.left.left = Node(-1)
root.left.right = Node(-4)
root.right.left = Node(-5)
root.right.right = Node(-6)
root.left.right.left = Node(4)
root.right.left.left = Node(7)
root.right.left.right = Node(4)
root.right.left.left.right = Node(-2)
result = []
findNode_DistanceDown(root, 2, result)
expected = [-1, -4, -5, -6]
print(result)
