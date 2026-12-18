"""LECTURE
In this lecture you will learn different operations on a linked list. Also, you will find implementation of linked list operations."""


class Node:
    def __init__(self, data) -> None:
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self) -> None:
        self.head = None
        self.tail = None

    def insert(self, data):
        llnode = Node(data)
        if not self.head:
            self.head = llnode
            self.tail = llnode
        else:
            self.tail.next = llnode
            self.tail = llnode
        print(f"Inserted {data}")

    def search(self, data):
        if not self.head:
            return "Linked list is empty"

        llnode = self.head
        while llnode:
            if llnode.data == data:
                print(f"{data} was found")
                return
            llnode = llnode.next

        print(f"{data} was not found")

    def display(self):
        if not self.head:
            print("Linked list is empty")
            return

        llnode = self.head
        while llnode:
            print(llnode.data, end=" ")
            llnode = llnode.next
        print()

    def delete(self, data):
        if not self.head:
            print("Linked list is empty")

        llnode = self.head
        prev = None

        if llnode and llnode.data == data:
            self.head = llnode.next
            print(f"element {data} removed from Linked List")
            return

        while llnode and llnode.data != data:
            prev = llnode
            llnode = llnode.next

        if not llnode:
            print(f"element {data} was not found")
            return

        prev.next = llnode.next
        if self.tail == llnode:  # if element to be deleted is tail
            self.tail = prev
        print(f"element {data} removed from Linked List")


ll = LinkedList()

ll.insert(6)
ll.insert(7)
ll.insert(8)
ll.display()

ll.delete(8)
ll.delete(9)

ll.insert(8)
ll.display()
ll.search(9)
ll.search(8)
