"""Find the kth Largest element in BST
Asked In: UberAkamaiAmazon
Given a binary search tree, write a function kth Largest to find the kth Largest element in it.

Example:

Input: root = [5,3,6,2,4,null,null,1], k = 3
       5
      / \
     3   6
    / \
   2   4
  /
 1
Output: 3
Problem level: Easy"""


class BST:
    class Node:
        def __init__(self, data, left=None, right=None) -> None:
            self.data = data
            self.left = left
            self.right = right
    
    def __init__(self) -> None:
        self.count = 0

    def insert(self, root, data):
        if not root:
            return self.Node(data)
        if data < root.data:
            root.left = self.insert(root.left, data)
        else:
            root.right = self.insert(root.right, data)
        return root

    def findKthLargest(self, root, kth_ele):
        if root:
            self.findKthLargest(root.right, kth_ele)

            self.count += 1
            if self.count == kth_ele:
                print(root.data)
                return root.data

            self.findKthLargest(root.left, kth_ele)


t = BST()

root = None
keys = [13, 14, 22, 25, 23, 32, 26, 28, 40]
for key in keys:
    root = t.insert(root, key)

print(t.findKthLargest(root, 3))
expected = 22

###########################Alternate#########################################

class Node:
    def __init__(self, data, left=None, right=None) -> None:
        self.data = data
        self.left = left
        self.right = right


def insert(root, data):
    if not root:
        return Node(data)
    if data < root.data:
        root.left = insert(root.left, data)
    else:
        root.right = insert(root.right, data)
    return root


def findKthLargest(root, kth_ele, count1, count2, count3):
    if root:
        findKthLargest(root.right, kth_ele, count1, count2, count3)

        count1[0] += 1
        count2 += 1
        count3 = count3+1
        print(root.data, count1, count2, count3)
        # if count == kth_ele:
        #     return root.data

        findKthLargest(root.left, kth_ele, count1, count2, count3)


root = None
keys = [13, 14, 22, 25, 23, 32, 26, 28, 40]
for key in keys:
    root = insert(root, key)

count1 = [0]
count2 = 0
count3 = 0
actual = findKthLargest(root, 3, count1, count2, count3)