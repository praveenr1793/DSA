"""Stack Introduction & Implementation
Asked In:
Stacks are dynamic data structures that follow the Last In First Out (LIFO) principle. The last item to be inserted into a stack is the first one to be deleted from it

Example:

Problem level:"""

class Stack:

    def __init__(self):
        self.stack = []

    def push(self, dataval):
# Used list push method to add element
        if dataval not in self.stack:
            self.stack.append(dataval)
            return True
        else:
            return False
        
# Used list pop method to remove element
    def pop(self):
        if len(self.stack) <= 0:
            return ("No element in the Stack")
        else:
            return self.stack.pop()

AStack = Stack()
AStack.push(1)
AStack.push(2)
AStack.push(3)
AStack.push(4)
print(AStack.stack)
print(AStack.pop())
print(AStack.pop())
print(AStack.stack)
