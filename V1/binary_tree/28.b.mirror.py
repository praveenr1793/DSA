

stack = []
queue = []


class Node:
    def __init__(self, key):
        self.key = key
        self.child = []

"""approach 1"""
def mirrorTree1(root):
    # write your code here
    if not root:
        return

    root.child.reverse()
    for child in root.child:
        mirrorTree1(child)
    return None

"""approach 2"""
def mirrorTree2(root):
    # write your code here
    if not root:
        return

    for child in root.child:
        mirrorTree2(child)
    root.child.reverse()
    return None

def printNodeLevelWise(root):
    # write your code here
    queue = [root]

    while queue:
        node = queue.pop(0)
        print(node.key, end = " ")

        for child in node.child:
            queue.append(child)
    print()


nroot2 = Node(10)
nroot2.child.append(Node(2))
nroot2.child.append(Node(34))
nroot2.child.append(Node(56))
nroot2.child.append(Node(100))
nroot2.child[2].child.append(Node(1))
nroot2.child[3].child.append(Node(7))
nroot2.child[3].child.append(Node(8))
nroot2.child[3].child.append(Node(9))

nroot1 = Node(10)
nroot1.child.append(Node(2))
nroot1.child.append(Node(34))
nroot1.child.append(Node(56))
nroot1.child.append(Node(100))
nroot1.child[2].child.append(Node(1))
nroot1.child[3].child.append(Node(7))
nroot1.child[3].child.append(Node(8))
nroot1.child[3].child.append(Node(9))


print("original:")
printNodeLevelWise(nroot1)
mirrorTree1(nroot1)
mirrorTree2(nroot2)
print(f"after mirror approach 1:")
printNodeLevelWise(nroot1)
print(f"after mirror approach 2:")
printNodeLevelWise(nroot2)





# mirrorTree1(root)
# printNodeLevelWise(root)


