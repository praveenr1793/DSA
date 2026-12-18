"""Clone a Linked List
Asked In: MyntraExpdiaMicrosoftJ P Morgan
You are given a double Link List with one reference of each node pointing to the next node just like in a single link list. The second reference however can point to any node in the list and not just the previous node.Write a program in O(n) time which will create a copy of this list Asked in : Myntra, Expdia, Microsoft, J P Morgan

Example:

Input  : 
[data=3, next=4, random=5]
[data=4, next=5, random=3]
[data=5, next=6, random=7]
[data=6, next=7, random=7]
[data=7, next=null, random=4]
Cloned list : 
[data=3, next=4, random=5]
[data=4, next=5, random=3]
[data=5, next=6, random=7]
[data=6, next=7, random=7]
[data=7, next=null, random=4]
Problem level: Medium"""


class Node:
    def __init__(self, data, next=None, random=None):
        self.data = data
        self.next = next
        self.random = random

def traverse(head):


    while head:
        if head.random:
            print(head.random.data)
        print(head.data)
        head = head.next
    return


def cloneLinkedList(head):
    ## 1. Create duplicate of each node of the original linked list

    # traverse the original linked list
    curr = head

    while curr:
        # duplicate each node of the linked list
        dup_node = Node(curr.data)

        # take pointer to the next node of original list
        next = curr.next

        # associate each duplicate node with next child of the original node
        curr.next = dup_node
        dup_node.next = next

        # advance to the next node of original list
        curr = next

    # traverse the modified linked list
    curr = head
    while curr:
        # if random pointer for original node exists, set it for the clone
        if curr.random:
            curr.next.random = curr.random.next
        curr = curr.next.next


    ## 3. extract the duplicate nodes from the modified linked list

    # construct a dummy node whose next pointer points to the head
    # of the cloned linked list
    curr = head
    dup_head = head.next
    dup_tail = None

    while curr:
        # take pointer to the next node in the original list
        next = curr.next.next

        # extract the duplicate
        if not dup_tail: # just for first element of dup ll
            dup_tail = curr.next
        else:
            dup_tail.next = curr.next
            dup_tail = curr.next
        
        # restore the original linked list
        curr.next = next

        # advance to the next node of original list
        curr = next


    return dup_head



if __name__ == '__main__':

    head = Node(3)
    head.next = Node(4)
    head.next.next = Node(5)
    head.next.next.next = Node(6)
    head.next.next.next.next = Node(7)

    head.random = head.next.next
    head.next.random = head
    head.next.next.random = head.next.next.next.next
    head.next.next.next.random = head.next.next.next.next
    head.next.next.next.next.random = head.next

    print("Original List:")
    traverse(head)

    clone = cloneLinkedList(head)

    print("\nCloned list:")
    traverse(clone)
