"""Construct Tree from PostOrder
Asked In: SamsungWalmartLabs
We have the inorder and postorder traversal sequence of a binary tree to generate the Binary tree Asked in : Samsung, WalmartLabs

Example:

inOrder[]   = {5, 9, 3, 6, 2, 7, 4, 8}
postOrder[] = {9, 5, 6, 3, 7, 8, 4, 2} 
Output:
          2
       /     \
     3         4
   /   \     /   \
  5     6    7    8
    \
      9
Hint : Use Inorder traversal and apply recursion on post order traversal to generate tree
Problem level: Hard"""


# Data structure to store a Binary Tree node
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


# Recursive function to perform inorder traversal of a binary tree
def inorderTraversal(root, result):
    if root is None:
        return

    inorderTraversal(root.left, result)
    result.append(root.key)
    inorderTraversal(root.right, result)


# Recursive function to perform postorder traversal of a binary tree
def postorderTraversal(root):
    if root is None:
        return

    postorderTraversal(root.left)
    postorderTraversal(root.right)
    print(root.key, end=" ")


# Recursive function to construct a binary tree from
# inorder and postorder traversals
def get_index(inorder, s, e, val):
    for i, ele in enumerate(inorder):
        if ele == val:
            return i


def buildTree(start, end, postorder, inorder, current):
    # Practise Yourself :  Write your code Here
    if start > end:
        return None

    curr_val = postorder[current[0]]
    node = Node(curr_val)

    current[0] -= 1
    if start == end:
        return node

    index = get_index(inorder, start, end, curr_val)
    # print(index)
    node.right = buildTree(index + 1, end, postorder, inorder, current)
    node.left = buildTree(start, index - 1, postorder, inorder, current)
    return node


# Construct a binary tree from inorder and postorder traversals
# This function assumes that the input is valid
# i.e. given inorder and postorder sequence forms a binary tree


def constructTree(inorder, postorder):
    # Practise Yourself :  Write your code Here
    last_index = len(inorder) - 1
    return buildTree(0, last_index, postorder, inorder, [last_index])


if __name__ == "__main__":
    """ Consider below tree
              1
            /   \
           /     \
          2       3
         /       / \
        /       /   \
       4       5     6
              / \
             /   \
            7     8
    """
    inorder = [4, 2, 1, 7, 5, 8, 3, 6]
    postorder = [4, 2, 7, 8, 5, 6, 3, 1]
    root = constructTree(inorder, postorder)
    result = []
    # traverse the constructed tree

    inorderTraversal(root, result)
    print("Inorder   : ", result, end="")
    print("\nPostorder : ", end="")
    postorderTraversal(root)
