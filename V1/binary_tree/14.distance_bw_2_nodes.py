"""Distance Between two Nodes
Asked In: BroadcomQualcomm
Find the distance between two keys in a binary tree, no parent pointers are given. Distance between two nodes is the minimum number of edges to be traversed to reach one node from other.

Example:

Input: 
         5
        / \
       3   6
      / \     \
     2   4       8
    /      \
   1          7
The distance between 1 and 4 is 3: [1 -> 2 -> 3 -> 4]

The distance between 1 and 8 is 5: [1 -> 2 -> 3 -> 5 -> 6 -> 8]
Problem level: Easy"""


"""Its combination of two probs: 1. Find LCS 2. Find distance of two nodes and sume it from LCA"""

result = []


class Node:
    def __init__(self, data):
        self.data = data
        self.left = self.right = None


def LowestCommonAncestor(root, n1, n2):
    # Write your code Here
    if not root:
        return

    if root.data in (n1, n2):
        return root

    left = LowestCommonAncestor(root.left, n1, n2)
    right = LowestCommonAncestor(root.right, n1, n2)

    if left and right:
        return root
    return left if left else right


def distance(root, target, dist):
    if not root:
        return

    if root.data == target:
        result.append(dist)
        return
    distance(root.left, target, dist + 1)
    distance(root.right, target, dist + 1)


# ok for all test cases required
def findDistance(root, n1, n2):
    # Write your Code Here
    lca_node = LowestCommonAncestor(root, n1, n2)

    distance(lca_node, n1, 0)
    distance(lca_node, n2, 0)

    return result[0] + result[1]


root = Node(3)
root.left = Node(4)
root.right = Node(5)
root.left.left = Node(6)
root.left.right = Node(7)
root.right.left = Node(8)
root.right.right = Node(9)
root.right.left.right = Node(10)
actual = findDistance(root, 6, 7)
print(actual)
expected = 2

root = Node(5)
root.left = Node(3)
root.right = Node(6)
root.left.left = Node(2)
root.left.right = Node(4)
root.left.left.left = Node(1)
root.right.right = Node(7)
root.left.right.right = Node(8)
actual = findDistance(root, 1, 8)
expected = 4
print(actual)
