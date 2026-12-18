"""Rearrange Linked List
Asked In: AmazonGoogle
Rearrange a Single Linked List in Time Complexity O(n) and Space Complexity O(1) such one node selected from start next node from end Asked in : Amazon, Google

Example:

Input : [1->2->3->4->5]
Rearrange the Input linkedList in the below format 
Output : [1->5->2->4->3]
Problem level: Hard"""


# A linked list node
class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next


# Function to print given linked list
def printList(head, result):
    ptr = head
    while ptr:
        result.append(ptr.data)
        ptr = ptr.next

    return result


# Iterative function to reverse nodes of linked list
def reverse(head):
    result = None
    current = head

    # Iterate through the list and move/insert each node to the
    # front of the result list (like a push of the node)
    while current:
        # tricky: note the next node
        next = current.next

        # move the current node onto the result
        current.next = result
        result = current

        # process next node
        current = next

    # fix head pointer
    return result


# Recursive function to construct a linked list by merging
# alternate nodes of two given linked lists
# Note in video we dicussed iterative approch to merge Linked List, this is another recursion approch to merge
def mergeLinkedList(a, b):
    # see if either list is empty
    if a is None:
        return b

    if b is None:
        return a

    # it turns out to be convenient to do the recursive call first --
    # otherwise a.next and b.next need temporary storage

    recur = mergeLinkedList(a.next, b.next)

    a.next = b  # one from b
    b.next = recur  # then the rest

    return a


# Function to split the linked list into two equal parts and return
# pointer to the second half
def findMiddle(head):
    prev = None
    slow = fast = head

    # find middle pointer
    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next

    # for odd nodes, fix middle
    if fast and fast.next is None:
        prev = slow
        slow = slow.next

    # make next of prev node None
    prev.next = None

    # return mid node
    return slow


# Function to rearrange given linked list in specific way
def rearrange(head):
    # base case
    if head is None:
        return

    # find second half of linked list
    mid = findMiddle(head)

    # reverse the second half
    mid = reverse(mid)

    # merge first and second half
    mergeLinkedList(head, mid)

"""Praveen's working solution!"""
def recursive_solution(head, ref):

    if not ref.next:
        next = head.next
        head.next = ref
        return next, ref

    head, temp = recursive_solution(head, ref.next)

    if head:
        if head == ref:
            temp.next = ref
            ref.next = None

        elif head.next == ref:
            temp.next = head
            next = head.next
            head.next = ref
            ref.next = None

        elif head.next != ref:  # else
            temp.next = head
            next = head.next
            head.next = ref

            return next, ref
    return None, None


def rearrange2(head):
    recursive_solution(head, head.next)
    return head
"""Praveen's working solution!"""

if __name__ == "__main__":
    head1 = None
    result = []
    for i in reversed(range(6)):
        head1 = Node(i + 1, head1)
    # head = [1, 2, 3, 4, 5, 6]
    rearrange(head1)
    printList(head1, result)
    print(f'Iterative solution: {result}')

    head2 = None
    result = []
    for i in reversed(range(6)):
        head2 = Node(i + 1, head2)
    # head = [1, 2, 3, 4, 5, 6]
    rearrange2(head2)
    printList(head2, result)
    print(f'recursive solution: {result}')


