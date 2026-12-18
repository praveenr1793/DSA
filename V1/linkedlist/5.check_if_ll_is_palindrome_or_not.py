"""Check Single Linked List is Palindrome or not
Asked In: CiscoSapLabs
Given a singly linked list, determine if it is a palindrome.

Example:

Input: 1->2->2->1
Output: true
Hint: Find middle and think of reversing
Problem level: Medium"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# ok for all test cases required

""" 1 2 3 4 5 6"""

""" 1 2 3 4 5 6 7"""


def find_middle(node):
    slow = fast = node
    prev = None

    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next

    iseven = False if fast else True  # odd if fast else even
    prev.next = None
    return slow, iseven


def compare(head, mid):
    if not mid:
        return head, True

    head, result = compare(head, mid.next)
    if result:
        if head.data == mid.data:
            return head.next, True
    return head.next, False


def ispalindrome(head):
    # Write Your code here
    # node = head

    mid, iseven = find_middle(head)

    if not iseven:  # mid.next if odd else mid
        mid = mid.next

    print(f"even: {iseven}, middle: {mid.data}, head: {head.data}")
    _, res = compare(head, mid)

    return res


"""Alternative isapalindrome method"""


def ispalindrome2(head):
    # Write Your code here
    # node = head

    mid, iseven = find_middle(head)

    if not iseven:  # mid.next if odd else mid
        mid = mid.next

    print(f"even: {iseven}, middle: {mid.data}, head: {head.data}")

    """mid = reverse(mid)"""

    return """compare(head, mid)"""


"""Linked List 1"""
one = Node(1)
two = Node(2)
three = Node(3)
four = Node(4)
five = Node(3)
six = Node(2)
seven = Node(1)
one.next = two
two.next = three
three.next = four
four.next = five
five.next = six
six.next = seven
seven.next = None
actual = ispalindrome(one)
expected = True
print(f"Is the linked list a Palindrome: {actual} \n")

"""Linked List 2"""
one = Node(1)
two = Node(2)
one.next = two
two.next = None
actual = ispalindrome(one)
expected = False
print(f"Is the linked list a Palindrome: {actual} \n")

"""Linked List 3"""
one = Node(1)
two = Node(2)
three = Node(2)
four = Node(1)
one.next = two
two.next = three
three.next = four
four.next = None
actual = ispalindrome(one)
expected = False
print(f"Is the linked list a Palindrome: {actual} \n")
