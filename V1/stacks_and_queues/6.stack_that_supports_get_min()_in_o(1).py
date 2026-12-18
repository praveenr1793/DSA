"""Stack that Supports getMin() in O(1)
Asked In: SapLabsLinkedin
Design a data structure which support push()/pop()/findminimum() operation in O(1) time Asked in : SapLabs, Linkedin

Example:

push(x) -- Push element x onto stack.
pop() -- Removes the element on top of the stack.
top() -- Get the top element.
getMin() -- Retrieve the minimum element in the stack.
If we do pop two times on stack, the stack becomes
29  --> top of the stack

19
18
When getMin() is called, it should return 18
which is the minimum in the current stack.
Problem level: Medium"""


class Stack:
    def __init__(self) -> None:
        self.min_val = None
        self.stack = []

    def push(self, val):
        if not self.stack:
            self.stack.append(val)
            self.min_val = val
        elif val < self.min_val:
            self.stack.append(
                2 * val - self.min_val
            )  # 2 * incoming_element - min_element
            self.min_val = val
        else:
            self.stack.append(val)

    def pop(self):
        if not self.stack:
            print("stack is empty")

        elif self.stack[-1] < self.min_val:
            self.min_val = 2 * self.min_val - self.stack.pop() # 2 * min_element - stack_top
        else:
            self.stack.pop()

    def get_min(self):
        print('Min number: ', end = '')
        return None if not self.stack else self.min_val

stack = Stack()  
  
stack.push(3) 
print(stack.get_min())

stack.push(5)  
print(stack.get_min())

stack.push(2)
print(stack.get_min())

stack.push(1) 
print(stack.get_min())

stack.pop() 
print(stack.get_min())

stack.pop()  
print(stack.get_min())

"""Solution 2

same as above implemented with object"""


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

    def __str__(self):
        return "Node({})".format(self.value)

    __repr__ = __str__


class Stack:
    def __init__(self):
        self.top = None
        self.count = 0
        self.minimum = None

    def __str__(self):
        temp = self.top
        out = []
        while temp:
            out.append(str(temp.value))
            temp = temp.next
        out = "\n".join(out)
        return "Top {} \n\nStack :\n{}".format(self.top, out)

    __repr__ = __str__

    def getMin(self):
        if self.top is None:
            return "Stack is empty"
        else:
            return self.minimum

    def isEmpty(self):
        if self.top == None:
            return True
        else:
            return False

    def __len__(self):
        self.count = 0
        tempNode = self.top
        while tempNode:
            tempNode = tempNode.next
            self.count += 1
        return self.count

    def peek(self):
        if self.top is None:
            print("Stack is empty")
        else:
            if self.top.value < self.minimum:
                print("Top Most Element is: {}".format(self.minimum))
            else:
                print("Top Most Element is: {}".format(self.top.value))

    def push(self, value):
        if self.top is None:
            self.top = Node(value)
            self.minimum = value

        elif value < self.minimum:
            temp = (2 * value) - self.minimum
            new_node = Node(temp)
            new_node.next = self.top
            self.top = new_node
            self.minimum = value
        else:
            new_node = Node(value)
            new_node.next = self.top
            self.top = new_node
        print("Number Inserted: {}".format(value))

    def pop(self):
        if self.top is None:
            print("Stack is empty")
        else:
            removedNode = self.top.value
            self.top = self.top.next
            if removedNode < self.minimum:
                print("Top Most Element Removed :{} ".format(self.minimum))
                self.minimum = (2 * self.minimum) - removedNode
            else:
                print("Top Most Element Removed : {}".format(removedNode))


stack = Stack()

stack.push(3)
stack.push(5)
stack.getMin()
stack.push(2)
stack.push(1)
stack.getMin()
stack.pop()
stack.getMin()
stack.pop()
stack.peek()
