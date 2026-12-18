"""Print All Nodes K Distance from Leaf Node in Binary Tree
Asked In: GoogleAmazon
Given a Binary Tree and a positive integer k, print all nodes that are distance k from a leaf node k distance from a leaf means k levels higher than a leaf node. For example, if k is more than the height of the Binary Tree, then nothing should be printed. Expected time complexity is O(n) where n is the number nodes in the given Binary Tree

Example:

Input: 
            [1]
          /   \
       [2]     [3]
      /  \     /  \
    [4]  [5] [6]  [7]
    /
  [8]
Here Output should be 1, and 2 for K=2 as both are at 2 distance from leaf nodes.?1 is at K=2 distance from 5 and  2 is K=2 distance from 8.
Problem level: Hard"""


class Node:
    def __init__(self, data) -> None:
        self.data = data
        self.left = None
        self.right = None

def printKDistantfromLeaf(root, k, path):
    if not root:
        return
    if not root.left and not root.right and len(path)-2-1>=0:
        print(f"{path[len(path)-2-1]} is at {k} distance from {root.data}")
        return
    path.append(root.data)
    printKDistantfromLeaf(root.left, k, path)
    printKDistantfromLeaf(root.right, k, path)
    path.pop()

root = Node(3)
root.left = Node(8)
root.right = Node(9)
root.left.left = Node(11)
root.left.right = Node(7)
root.left.right.left = Node(6)
root.left.right.right = Node(12)
root.right.left = Node(8)
root.right.right = Node(3)
actual = printKDistantfromLeaf(root,3,[])
expected = [3]

# self.assertEqual(actual, expected)

                            #         3
                            #     8           9
                            # 11      7        8   3
                            #     6       12