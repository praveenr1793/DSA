# Data structure to store a Binary Tree node
class Node:
    def __init__(self, data=None, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def tree_traversal(root, hdist, vlevel, map):
    if not root:
        return

    if hdist not in map or map[hdist][1] <= vlevel:
        map[hdist] = [root.data, vlevel]

    tree_traversal(root.left, hdist - 1, vlevel + 1, map)
    tree_traversal(root.right, hdist + 1, vlevel + 1, map)


# Function to print the bottom view of given binary tree
def bottamViewView(root):
    # Practise Yourself :  Write your code Here
    map = {}
    tree_traversal(root, 0, 0, map)
    return [map[key][0] for key in sorted(map.keys())]


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.right = Node(4)
root.right.left = Node(5)
root.right.right = Node(6)
root.right.left.left = Node(7)
root.right.left.right = Node(8)

root =  Node(20)
root.left =  Node(8)
root.right =  Node(22);
root.left.left =  Node(5);
root.left.right =  Node(3);
root.right.left =  Node(4);
root.right.right =  Node(25);
root.left.right.left =  Node(10);
root.left.right.right =  Node(14);

result = []
result = bottamViewView(root)
print(result)
