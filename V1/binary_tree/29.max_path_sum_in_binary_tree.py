"""Maximum Path Sum in a Binary Tree
Asked In: FlipkartVMware
Given a non-empty binary tree, find the maximum path sum in Time Complexity O(n) Asked in : Flipkart, VMware

Example:

[The maximum sum in a binary tree is the largest sum that can be found in a path which may start and end at any node in the tree.]

input 1:  
 [1,2,3]
        1
      / \
     2   3

Input2: [-10,9,20,null,null,15,7]

  -10
   / \
  9   20
      / \
    15   7
Problem level: Medium"""


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


max_path_sum = float('-inf')


def findMaxPathSumBT(root):
    if not root:
        return 0
    global max_path_sum
    left_sum = findMaxPathSumBT(root.left)
    right_sum = findMaxPathSumBT(root.right)
    # Practise Yourself :  Write your code Here

   # Max path for parent call of root. This path must include at most one child of root 
    max_sum = max(max(left_sum, right_sum) + root.data, root.data) # / or * or \

    # Max top represents the sum when the node under consideration is the root of the maxSum path and no ancestor of root are there in max sum path  
    max_sum2 = max(max_sum, left_sum + right_sum + root.data) #  /-\

    # Global variable to store the changes Store the maximum result 
    max_path_sum = max(max_path_sum, max_sum2)
    return max_sum



root = Node(1)  
root.left = Node(2)  
root.right = Node(3)  
expected = 6

root = Node(10)
root.left = Node(2)
root.right = Node(-25)
root.left.left = Node(20)
root.left.right = Node(1)
root.right.left = Node(3)
root.right.right = Node(4)
expected = 32

root = Node(10) 
root.left = Node(2)
root.right = Node(15)
root.left.left = Node(-4)
root.left.right = Node(-6) 
root.left.left.left = Node(28)
root.left.left.right = Node(-22)
root.right.right = Node(-25)
root.right.right.left = Node(3)
root.right.right.right = Node(4) 


findMaxPathSumBT(root)
print ('Max path sum is' , max_path_sum)


