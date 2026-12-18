"""Maximum sum of leaf to root path in a Binary Tree
Asked In: MicrosoftSwiggy
Find the maximum sum leaf to root path in a Binary Tree. Means in all the paths from root to leaves, find the path which has the maximum sum

Example:

Input: 
          1
        /   \
       2        1
      /  \      \
     4      5      7
Output:  9
Problem level: Easy"""


class newNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def maxSumPath(root, sum, max_sum): #preorder
    # Write your code here
    if not root:
        return max_sum

    sum += root.data
    if sum > max_sum:
        max_sum = sum

    max_sum = maxSumPath(root.left, sum, max_sum)

    max_sum = maxSumPath(root.right, sum, max_sum)

    return max_sum


def inorder(root, sum, max_sum): #preorder
    # Write your code here
    if not root:
        return max_sum



    max_sum = maxSumPath(root.left, sum, max_sum)

        sum += root.data
    if sum > max_sum:
        max_sum = sum

    max_sum = maxSumPath(root.right, sum, max_sum)

    return max_sum

root = None
root = newNode(9)
root.left = newNode(-3)
root.right = newNode(6)
root.left.left = newNode(7)
root.left.right = newNode(-5)
max_sum = 0
sum = 0
actual = maxSumPath(root, sum, max_sum)
expected = 15
print(actual)


root = None
root = newNode(1)
root.left = newNode(2)
root.right = newNode(1)
root.left.left = newNode(4)
root.left.right = newNode(5)
root.right.right = newNode(7)
max_sum = 0
sum = 0
actual = maxSumPath(root, sum, max_sum)
expected = 9
print(actual)

"""FYI"""
def printPath( root,target_leaf):
 
    # base case
    if (root == None):
        return False
 
    # return True if this node is the target_leaf
    # or target leaf is present in one of its
    # descendants
    if (root == target_leaf or
        printPath(root.left, target_leaf) or
        printPath(root.right, target_leaf)) :
        print( root.data, end = " ")
        return True
     
    return False
 
max_sum_ref = 0
target_leaf_ref = None
 
# This function Sets the target_leaf_ref to refer
# the leaf node of the maximum path sum. Also,
# returns the max_sum using max_sum_ref
def getTargetLeaf(Node, curr_sum):
     
    global max_sum_ref
    global target_leaf_ref
     
    if (Node == None):
        return
 
    # Update current sum to hold sum of nodes on path
    # from root to this node
    curr_sum = curr_sum + Node.data
 
    # If this is a leaf node and path to this node has
    # maximum sum so far, then make this node target_leaf
    if (Node.left == None and Node.right == None): 
        if (curr_sum > max_sum_ref) :
            max_sum_ref = curr_sum
            target_leaf_ref = Node
         
    # If this is not a leaf node, then recur down
    # to find the target_leaf
    getTargetLeaf(Node.left, curr_sum)
    getTargetLeaf(Node.right, curr_sum)