"""
Reverse K Linked List
Asked In: CiscoInmobiBroadcomOLAExpedia
Given a linked list, reverse the nodes of a linked list k at a time and return its modified list in Time Complexity O(n) .Asked in : Cisco, Inmobi, Broadcom, OLA, Expedia

Example:

Given this linked list: 1->2->3->4->5
For k = 2, you should return: 2->1->4->3->5
Problem level: Medium"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def reverse(self, head):
        # Practise Yourself : Write your code Here
        if not head:
            print("list is empty")
            return
        curr = head
        prev = None

        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next

        return prev

    def reverse_k(self, head, k):
        # Practise Yourself : Write your code Here
        if not head:
            print("list is empty")
            return

        curr = head
        prev = None
        count = 0

        while count < k and curr:
            count += 1
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next

        if curr:
            head.next = self.reverse_k(curr, k)
        return prev

    # Function to insert a new node at the beginning
    def insert(self, new_data):
        new_node = Node(new_data)
        new_node.next = self.head
        self.head = new_node

    def printList(self, result):
        temp = self.head
        while temp:
            result.append(temp.data)
            temp = temp.next
        return result


list1 = LinkedList()
list1.insert(4)
list1.insert(2)
list1.insert(8)
list1.insert(5)
list1.insert(1)
list1.insert(6)
list1.insert(3)
list1.insert(7)

print("Original LL")
print(list1.printList([]))

print("After reversing LL")
list1.head = list1.reverse(list1.head)
print(list1.printList([]))

print("After k reversing LL")
list1.head = list1.reverse_k(list1.head, 3)
print(list1.printList([]))