"""Check if two N-ary trees are Mirror image or not
Asked In: GoogleUber
Two n-ary trees given , Check if they are mirror of each other or not In Time and Space Complexity O(n) Asked in : Google, Uber

Example:

              1
           /  |    \
          2    3     4
        /  \  |     /    \
       5     67     8      9
               1
         /    |   \   
        4     3    2
      /   \   |   /  \
     9      8 7 6      5
Problem level: Hard"""

stack = []
queue = []


class Node:
    def __init__(self, key):
        self.key = key
        self.child = []


def tree1(root):
    if not root:
        return

    stack.append(root.key)

    for node in root.child:
        tree1(node)


def tree2(root):
    if not root:
        return

    for node in root.child:
        tree2(node)
    queue.append(root.key)


def are_mirror_images(root, root2):
    tree1(root)
    tree2(root2)

    while stack or queue:
        if stack.pop() != queue.pop(0):
            return False
    return True


root = Node(10)
root.child.append(Node(2))
root.child.append(Node(34))
root.child.append(Node(56))
root.child.append(Node(100))
root.child[2].child.append(Node(1))
root.child[3].child.append(Node(7))
root.child[3].child.append(Node(8))
root.child[3].child.append(Node(9))

root2 = Node(10)
root2.child.append(Node(100))
root2.child.append(Node(56))
root2.child.append(Node(34))
root2.child.append(Node(2))
root2.child[0].child.append(Node(9))
root2.child[0].child.append(Node(8))
root2.child[0].child.append(Node(7))
root2.child[1].child.append(Node(1))


def printNodeLevelWise(root):
    # write your code here
    queue = [root]

    while queue:
        node = queue.pop(0)
        print(node.key, end = " ")

        for child in node.child:
            queue.append(child)
    print()
# print("Level order traversal Before Mirroring")
printNodeLevelWise(root)
printNodeLevelWise(root2)

print(f"are two trees mirror images: {are_mirror_images(root, root2)}")

"""-------------------------------------------------------------------------------------------------------"""


print("""____________________________________FYI____________________________________""")

print("""approach 2: use stack with tree 2""")


root3 = Node(10)
root3.child.append(Node(100))
root3.child.append(Node(56))
root3.child.append(Node(34))
root3.child.append(Node(2))
root3.child[0].child.append(Node(9))
root3.child[0].child.append(Node(8))
root3.child[0].child.append(Node(7))
root3.child[1].child.append(Node(1))

s = []
def tree3(root):
    if not root:
        return

    s.append(root.key)
    for i in range(len(root.child)-1, -1, -1):
        tree2(root.child[i])

printNodeLevelWise(root)
printNodeLevelWise(root3)

