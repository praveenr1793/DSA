"""Merge two Sorted Linked List
Asked In: WalmartLabsAmazonEMC2
Given two sorted linked lists, merge them so that the resulting linked list is also sorted in Time Complexity O(n) and Space Complexity(1) Asked in : WalmartLabs, Amazon, EMC2

Example:

Problem level: Medium"""


class LLNode:
    def __init__(self, data) -> None:
        self.data = data
        self.next = None


def display(node):
    if not node:
        print("Linked list is empty")
        return

    while node:
        print(node.data, end=" ")
        node = node.next
    print()


def merge(first, second):
    if not second:
        return first

    if not first:
        return second

    """Take smallest of both list as the first head"""
    head = None
    if first.data <= second.data:
        head = first
        first = first.next
    else:
        head = second
        second = second.next

    tail = head

    while first and second:
        if first.data <= second.data:
            tail.next = first
            tail = first
            first = first.next

        elif second.data <= first.data:
            tail.next = second
            tail = second
            second = second.next

    if first:
        tail.next = first
    elif second:
        tail.next = second

    return head


if __name__ == "__main__":
    first = [1, 4, 6, 8]
    second = [2, 3, 5, 7]

    """prepare linked list"""
    head1 = tail1 = LLNode(first[0])
    head2 = tail2 = LLNode(second[0])

    def get_ll(tail, array):
        for ele in array:
            tail.next = LLNode(ele)
            tail = tail.next

    get_ll(tail1, first[1:])
    get_ll(tail2, second[1:])

    display(head1)
    display(head2)

    new_ll = merge(head1, head2)
    display(new_ll)
