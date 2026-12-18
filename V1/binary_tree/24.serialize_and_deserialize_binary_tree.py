"""Serialize and Deserialize Binary Tree
Asked In: MicrosoftQualcommJ P morganSandisk
Design an algorithm and write code to serialize and deserialize a binary tree. Writing the tree to a file is called 'serialization' and reading back from the file to reconstruct the exact same binary tree is 'deserialization' in Time and Space Complexity O(n) Asked in : Microsoft, Qualcomm, J P morgan, Sandisk

Example:

[Preorder traversal takes O(n) time to visit each node once, where n denotes to count of nodes in this tree. So serialize takes O(n) time]
[For deserialize, it divides data into n parts by recursion. So its time is O(n) ]
Time : n + n = O(n)
[For Space Complexity O(n) because of n recursions at most]
Problem level: Hard"""


"""Additionally make sure you write serialized output to file and read it back from file to deserialize."""
class Node:
    def __init__(self, data) -> None:
        self.data = data
        self.left = None
        self.right = None


preorder_result = []

def serialize(root):
    if not root:
        preorder_result.append(-1)
        return
    preorder_result.append(root.data)
    serialize(root.left)
    serialize(root.right)


def deserialize(index):
    index += 1
    if preorder_result[index] == -1:
        return None, index
    node = Node(preorder_result[index])
    node.left, index = deserialize(index)
    node.right, index = deserialize(index)
    return node, index


root = Node(6)
root.left = Node(4)
root.right = Node(10)
root.left.right = Node(5)
root.right.right = Node(12)
root.right.left = Node(8)

serialize(root)
print(f"serialized output: {preorder_result}")

new_root = deserialize(-1)[0]


res = []
def pretree(root):
    if not root:
        return
    res.append(root.data)
    pretree(root.left)
    pretree(root.right)

pretree(new_root)
print(f"deserialized output: {res}")



"""FYI"""

# tree = TreeNode(15)
tree = TreeNode(7)
# tree.insert_node(tree, 10)
tree.insert_node(tree, 11)
tree.insert_node(tree, -1)
tree.insert_node(tree, 17)
tree.insert_node(tree, 35)
# # print_tree(tree)

    def insert_node(self, root, key):
        to_insert = TreeNode(key)
        curr = root
        while curr:
            if curr.get_key() < key:
                if curr.right == None:
                    curr.right = to_insert
                    return to_insert
                curr = curr.right
            elif curr.get_key() > key:
                if curr.left == None:
                    curr.left = to_insert
                    return to_insert
                curr = curr.left
        return None