"""Flattering of LinkedList
Asked In: LinkedinYahooMicrosoft
Linked list is given also, in addition to the next reference, each node has a child pointer that can point to a separate list. With the head node, flatten the list to a single-level linked list in Time Complexity O(n) Asked in : Linkedin, Yahoo, Microsoft

Example:

Input: head = [1,2,null,3]
Output: [1,3,2]
Explanation:
The input multilevel linked list is as follows:
1---2---NULL
|
3---NULL
Problem level: Medium"""


# Data structure to represent a special linked list node with an
# additional down pointer
class Node:
    def __init__(self, data, next=None, down=None):
        self.data = data
        self.next = next
        self.down = down


def merge(first, second):
    if not second:
        return first

    if not first:
        return second

    """Take smallest of both list as the first head"""
    head = None
    if first.data <= second.data:
        head = first
        first = first.down
    else:
        head = second
        second = second.down

    tail = head

    while first and second:
        if first.data <= second.data:
            tail.down = first
            tail = first
            first = first.down

        elif second.data <= first.data:
            tail.down = second
            tail = second
            second = second.down

    if first:
        tail.down = first
    elif second:
        tail.down = second

    return head

def print_list(head):
    res = []

    while head:
        res.append(head.data)
        head = head.down
    print(res)

def flatten(head):
    if not head:# or not head.next:
        return head

    head.next = flatten(head.next)
    return merge(head, head.next)


def createVerticalList(head, A):
    for key in A:
        head = Node(key, None, head)
    return head




if __name__ == "__main__":
    first = [8, 6, 4, 1]
    second = [7, 3, 2]
    third = [9, 5]
    fourth = [12, 11, 10]

    head = createVerticalList(None, first)
    head.next = createVerticalList(None, second)
    head.next.next = createVerticalList(None, third)
    head.next.next.next = createVerticalList(None, fourth)

    head = flatten(head)
    print_list(head)
