"""Mirror Image of Binary Tree
Asked In: GoogleFacebookFlipkart
Mirror of a Tree: Mirror of a Binary Tree T is another Binary Tree M(T) with left and right children of all non-leaf nodes interchanged

Example:

Input:
     4
   /   \
  2     7
 / \   / \
1   3 6   9
Output:
     4
   /   \
  7     2
 / \   / \
9   6 3   1
Problem level: Medium"""


class Node:
    def __init__(self, key, left=None, right=None):
        self.key = key
        self.left = left
        self.right = right

"""approach 1"""
def convertToMirror1(root):
    # Write your code here
    if not root:
        return

    root.left, root.right = root.right, root.left

    convertToMirror1(root.left)
    convertToMirror1(root.right)
    return

"""approach 2"""
def convertToMirror2(root):
    # Write your code here
    if not root:
        return

    left = convertToMirror2(root.left)
    right= convertToMirror2(root.right)

    root.left = right
    root.right = left
    return root

def printNodeLevelWise(root):
# write your code here
    queue = [root]

    while queue:
        node = queue.pop(0)
        print(node.key, end = " ")

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    print()

if __name__ == "__main__":
    broot1 = Node(1)
    broot1.left = Node(2)
    broot1.right = Node(3)
    broot1.right.left = Node(4)
    broot1.right.right = Node(5)

    broot2 = Node(1)
    broot2.left = Node(2)
    broot2.right = Node(3)
    broot2.right.left = Node(4)
    broot2.right.right = Node(5)

    print("original:")
    printNodeLevelWise(broot1)
    convertToMirror1(broot1)
    print("mirror after approach 1:")
    printNodeLevelWise(broot1)

# print("Level order traversal Before Mirroring")
    print("original:")
    printNodeLevelWise(broot2)
    convertToMirror2(broot2)
    print("mirror after approach 2:")
    printNodeLevelWise(broot2)
