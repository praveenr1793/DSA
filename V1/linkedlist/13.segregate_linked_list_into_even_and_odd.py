"""Segregate Linked List into Even and Odd
Asked In: CitrixFacebookNovel
Given a Linked List of integers, write a function to modify the linked list such that all even numbers appear before all the odd numbers in the modified linked list. Also, keep the order of even and odd numbers same.

Example:

Input: 8->12->10->5->4->1->6->NULL
Output: 8->12->10->4->6->5->1->NULL
Hint: Think of separating the list into two lists of even and odd by traversing list Once
Problem level: Medium"""

import collections
import unittest


class Node:
    def __init__(self, data):
        self.data = data  # Assign data
        self.next = None


# ok for all test cases required
def insert(head_ref, new_data):
    # allocate node
    new_node = Node(new_data)

    # link the old list off the new node
    new_node.next = head_ref

    # move the head to pochar to the new node
    head_ref = new_node

    return head_ref


# return the list from resultant Linkedlist
def createList(head):
    # Write your code here
    res = []
    while head:
        res.append(head.data)
        head = head.next
    return res


# return linkedlist of even and odd Segregate
def evenOdd(head):
    # Write your code here
    if not head:
        print("List is empty")
        return

    even = Node(None); odd = Node(None)

    even_head= even; odd_head = odd
    
    while head:
        if head.data % 2 == 0:
            even.next = Node(head.data)
            even = even.next
        else:
            odd.next = Node(head.data)
            odd = odd.next
        head = head.next

    even.next = odd_head.next
    return even_head.next


head = None
head = insert(head, 10)
head = insert(head, 9)
head = insert(head, 8)
head = insert(head, 7)
head = insert(head, 6)
head = insert(head, 5)
head = insert(head, 4)
head = insert(head, 3)
head = insert(head, 2)
head = insert(head, 1)
print(f"Original list: {createList(head)}")
resHead = evenOdd(head)
print(f"Even Odd list: {createList(resHead)}")
expected = [2, 4, 6, 8, 10, 1, 3, 5, 7, 9]