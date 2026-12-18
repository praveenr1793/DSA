"""Check Nodes of Binary Tree is Cousins
Asked In: OracleCitrix
Two nodes of a binary tree are cousins if they have the same depth, but have different parents. We are given the root of a binary tree with unique values, and the values x and y of two different nodes in the tree. Return true if and only if the nodes corresponding to the values x and y are cousins

Example:

Input 
      6
   /   \
  3     5
 / \   / \
7   8 1   3
Say two node be 7 and 1, result is TRUE.
Say two nodes are 3 and 5, result is FALSE
Problem level: Medium"""


class Node:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def find_level(root, element, level):
    if not root:
        return None
    if root.data == element:
        return level
    left = find_level(root.left, element, level + 1)
    right = find_level(root.right, element, level + 1)

    return left if left else right


def has_same_parent(root, elem1, elem2):
    if not root:
        return False
    if (
        (root.left and root.left.data == elem1) # checks for the left and right child equals elem1 and elem2
        and (root.right and root.right.data == elem2)
        or (root.left and root.left.data == elem2)
        and (root.right and root.right.data == elem1)
    ):
        return True

    left = has_same_parent(root.left, elem1, elem2)
    right = has_same_parent(root.right, elem1, elem2)
    return left if left else right


def isTheyCousins(root, elem1, elem2):
    # write your code here
    level_elem1 = find_level(root, elem1, 0)
    level_elem2 = find_level(root, elem2, 0)

    if level_elem1 == level_elem2:
        if not has_same_parent(root, elem1, elem2):
            return True
    return False


if __name__ == "__main__":
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right.left = Node(6)
    root.right.right = Node(7)

    if isTheyCousins(root, 5, 6):
        print("The given nodes are cousins")
    else:
        print("The given nodes are not cousins")
