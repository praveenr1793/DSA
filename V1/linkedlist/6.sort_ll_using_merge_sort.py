"""Sort Linked List using Merge Sort
Asked In: GoogleAmazonFlipkart
You are given a linked list as input , you need to sort it using merge sort algorithm using merge sort in Time Complexity O(nLogn) Asked in : Google, Amazon, Flipkart

Example:

The unsorted Linked-list: 14 20 78 98 20 45
 Linked List  after Sorting: 14 20 20 45 78 98
Problem level: Hard"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # insert new value to linked list
    # using insert method
    def insert(self, new_value):
        # Allocate new node
        new_node = Node(new_value)
        # if head is None, initialize it to new node
        if self.head is None:
            self.head = new_node
            return
        curr_node = self.head
        while curr_node.next is not None:
            curr_node = curr_node.next
        # Append the new node at the end
        # of the linked list
        curr_node.next = new_node

    def merge(self, first, second):  # 4th problem
        if not second:
            return first

        if not first:
            return second

        """Take smallest of both list as the first head"""
        head = None
        if first.data <= second.data:
            head = first
            first = first.next
        else:
            head = second
            second = second.next

        tail = head

        while first and second:
            if first.data <= second.data:
                tail.next = first
                tail = first
                first = first.next

            elif second.data <= first.data:
                tail.next = second
                tail = second
                second = second.next

        if first:
            tail.next = first
        elif second:
            tail.next = second

        return head

    def find_middle(self, node):  # 5th problem
        slow = fast = node
        prev = None

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        iseven = False if fast else True  # odd if fast else even
        prev.next = None
        return slow

    def mergeSort(self, hed):
        # Practise Yourself :  Write your code Here
        if not hed.next:
            return hed
        mid = self.find_middle(hed)

        left = self.mergeSort(hed)
        right = self.mergeSort(mid)

        merged_ll = self.merge(left, right)

        return merged_ll


def printList(list1):
    if not list:
        return
    res = []
    while list1:
        res.append(list1.data)
        list1 = list1.next
    print(res)


result = []
list1 = LinkedList()
list1.insert(2)
list1.insert(3)
list1.insert(1)
printList(list1.head)
list1.head = list1.mergeSort(list1.head)
printList(list1.head)
