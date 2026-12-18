"""Binary Tree to Doubly Linked List Conversion
Asked In: AmazonMicrosoftFlipkartWalmartLabs
Convert BT to DLL such that the left pointer of the node should be pointing to the previous node in the doubly linked list, and the right pointer should be pointing to the next node in the doubly linked list in Time Complexity O(n) and Space O(Height) Asked in : Amazon, Microsoft, Flipkart, WalmartLabs

Example:

[O(height) memory complexity as it will consume memory on the stack up to the height of binary tree ‘h’. It will be O(log n) for balanced tree and in worst case can be O(n) ] 

     13
   /     \
14        20
/            \
25             28
25=14=28=13=20
Hint : InOrder successor can help to convert BT to DLL
Problem level: Medium"""


class Node:
    def __init__(self, data, left=None, right=None) -> None:
        self.data = data
        self.left = left
        self.right = right


class BinaryTreeToDLL:
    def __init__(self):
        self.root = None
        self.head = None
        self.tail = None

    def convert_tree_to_dll(self, root):
        if not root:
            return
        self.convert_tree_to_dll(root.left)
        if not self.head:
            self.head = root
            self.tail = root
        else:
            self.tail.right = root
            root.left = self.tail
            self.tail = root
        self.convert_tree_to_dll(root.right)

    def display_dll(self):
        result = []
        if not self.head:
            return "Empty DLL"
        node = self.head
        while node:
            result.append(node.data)
            node = node.right

        return result


bt = BinaryTreeToDLL()

# Add nodes to the binary tree
bt.root = Node(1)
bt.root.left = Node(2)
bt.root.right = Node(3)
bt.root.left.left = Node(4)
bt.root.left.right = Node(5)
bt.root.right.left = Node(6)
bt.root.right.right = Node(7)


# Converts the given binary tree to doubly linked list
bt.convert_tree_to_dll(bt.root)

# Displays the nodes present in the list
print(bt.display_dll())
