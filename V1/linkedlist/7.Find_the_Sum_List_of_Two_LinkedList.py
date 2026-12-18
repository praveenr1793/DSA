"""Find the Sum List of Two LinkedList
Asked In: FlipkartAmazon
Given two numbers represented by two linked lists, write a function that returns the sum list. The sum list is linked list representation of the addition of two input numbers. It is not allowed to modify the lists. Also, not allowed to use explicit extra space

Example:

First List: 6->7->4  // represents number 674
  Second List: 9->5->3 //  represents number 953
 OutPut : 1->6->2->7  // represents number 1627
Hint: Think of using recursion for adding numbers in the node
Problem level: Hard

"""


import unittest


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# ok for all test cases required
class LinkedList:
    def __init__(self):
        self.head = None

    # Function to insert a new node at the beginning
    def push(self, new_data):
        new_node = Node(new_data)
        new_node.next = self.head
        self.head = new_node


carry = 0
result = None
cur = None


# Add contents of two linked lists and return the head
# node of resultant list
def size_ll(node):
    count = 0

    while node:
        count += 1

        node = node.next
    return count


def insert(val):
    global result

    res_node = Node(val)
    res_node.next = result
    result = res_node


def add_same_size_ll(head1, head2):
    if not head1:
        return

    add_same_size_ll(head1.next, head2.next)
    global carry

    sum = head1.data + head2.data + carry

    rem = sum % 10
    carry = sum // 10

    insert(rem)

def propogatecarry(first):
    global carry, cur

    if first != cur:
        propogatecarry(first,next)

    sum = first.data + carry
    sum = sum % 10
    carry = sum // 10

    insert(sum)

def addTwoLists(first, second):
    if not second:
        return first

    if not first:
        return second

    fsize = size_ll(first)
    ssize = size_ll(second)

    global cur, carry

    if fsize == ssize:
        print("in")
        add_same_size_ll(first, second)

    else:
        print("out")
        if fsize < ssize:
            first, second = second, first

        f = first
        diff = fsize - ssize


        while diff > 0:
            cur = f
            f = f.next
            diff -= 1
        add_same_size_ll(f, second)
        propogatecarry(first)
    if carry>0:
        insert(carry)
    return


# Utility function to return list of resultant linkedlist
def printList(head):
    temp = head
    while temp:
        print(temp.data)
        temp = temp.next
    return None


first = LinkedList()
second = LinkedList()
first.push(4)
first.push(6)
second.push(8)
second.push(4)
resList = addTwoLists(first.head, second.head)
printList(result)
expected = [1, 1, 2]



first = LinkedList()
second = LinkedList()
first.push(4)
first.push(7)
first.push(6)
second.push(3)
second.push(5)
second.push(9)
addTwoLists(first.head, second.head)
printList(result)
expected = [1, 6, 2, 7]
