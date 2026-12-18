"""Circular Queue Introduction & Implementation
Asked In:
circular queue is a linear data structure in which operations are performed based on the FIFO (First In First Out) principle; t?he last position is connected back to the first position to make a circle

Example:

Problem level:"""


class CircularQ:
    def __init__(self, k):
        self.k = k
        self.queue = [None] * k
        self.head = self.tail = -1

    # Insert an element into the circular queue
    def enqueue(self, data):
        if (self.tail + 1) % self.k == self.head:
            print("Circular queue is full")

        elif self.tail == -1:
            self.head = self.tail = 0
            self.queue[self.tail] = data

        else:
            self.tail = (self.tail + 1) % self.k
            self.queue[self.tail] = data

    # Delete an element from the circular queue
    def dequeue(self):
        if self.head == -1:
            print("Circular queue is empty")

        elif self.head == self.tail:
            temp = self.queue[self.head]
            self.head = self.tail = -1
            return temp

        else:
            temp = self.queue[self.head]
            self.head = (self.head + 1) % self.k
            return temp

    def print_cqueue(self):

        if self.head == -1:
            print('Circular queue is empty')
        elif self.head <= self.tail:
            for i in range (self.head, self.tail +1):
                print(self.queue[i], end = " ")
            print()
        else:
            for i in range (self.head, self.k):
                print(self.queue[i], end = " ")
            for i in range (0, self.tail +1):
                print(self.queue[i], end = " ")
            print()

print('Remove element from empty queue')
obj = CircularQ(5)
obj.print_cqueue()
print()

obj.enqueue(1)
obj.enqueue(2)
obj.enqueue(3)
obj.enqueue(4)
obj.enqueue(5)
print("Initial queue")
obj.print_cqueue()
print()

obj.dequeue()
print("After removing an element from the queue")
obj.print_cqueue()
print()

obj.enqueue(6)
obj.print_cqueue()
print()

print("Adding 6th element to a CQ of size 5")
obj.enqueue(7)
obj.print_cqueue()
