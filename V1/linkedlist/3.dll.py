"""Doubly Linked List Operations
Asked In:
Doubly Linked List Implementation covered in this lecture. Doubly Linked List (DLL) contains an extra pointer, typically called previous pointer, together with next pointer and data which are there in singly linked list

Example:

Problem level:"""


class Node:
    def __init__(self, data) -> None:
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self) -> None:
        self.head = None
        self.tail = None

    def insert(self, data):
        llnode = Node(data)
        if not self.head:
            self.head = llnode
            self.tail = llnode
        else:
            llnode.prev = self.tail
            self.tail.next = llnode
            self.tail = llnode
        print(f"Inserted {data}")

    def search(self, data):
        if not self.head:
            print("Linked list is empty")
            return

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

        while llnode:
            if llnode.data == data:
                if self.head == llnode:
                    self.head = llnode.next


                if llnode.next:
                    llnode.next.prev = llnode.prev

                else:# if element to be deleted is tail
                    self.tail = llnode.prev

                if llnode.prev:
                    llnode.prev.next = llnode.next
                print(f"Element {data} was removed")
                return
            llnode = llnode.next
        print(f"Element {data} was not found")


ll = DoublyLinkedList()

ll.insert(6)
ll.insert(7)
ll.insert(8)
ll.display()

ll.delete(6)
ll.delete(9)

ll.insert(6)
ll.display()
ll.search(9)
ll.search(6)
