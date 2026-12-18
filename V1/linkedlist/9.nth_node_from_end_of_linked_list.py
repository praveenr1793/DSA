"""Nth Node from end of the LinkedList in O(n) Time Complexity
Asked In: SamsungRadisys
Given a Linked List and a number n, write a function that returns the value at the n’th node from the end of the Linked List.

Example:

Input:
N = 2
LinkedList: 1->2->3->4->5->6->7->8->9
Output: 8
Hint: Rather  than recursion think of traversing with a gap of n
Problem level: Medium"""


class Node:
    def __init__(self, new_data):
        self.data = new_data
        self.next = None


# ok for all test cases required
class LinkedList:
    def __init__(self):
        self.head = None

    def push(self, new_data):
        new_node = Node(new_data)
        new_node.next = self.head
        self.head = new_node


def printNthFromLast1(head, n):
    if not head:
        return 1, None

    i, data = printNthFromLast1(head.next, n)

    if i == n:
        return i + 1, head.data
    return i + 1, data


def printNthFromLast(head, n):
    main = head
    ref = head

    if not head:
        print("Linked list is empty")

    count = 0
    while count < n:

        main = main.next
        count += 1

    while main:
        main = main.next
        ref = ref.next
    return ref.data

llist = LinkedList()
llist.push(20)
llist.push(4)
llist.push(15)
llist.push(35)
actual = printNthFromLast(llist.head, 2)
expected = 15
print(actual)

llist = LinkedList()
llist.push(1)
llist.push(2)
llist.push(3)
llist.push(4)
llist.push(5)
llist.push(6)
actual = printNthFromLast(llist.head, 3)
expected = 4
print(actual)

