"""Intersection point of the two LinkedList
Asked In: Amazon.FlipkartWalmartLabsAriba
Write a program to find the node at which the intersection of two singly linked lists begins.

Example:

List1:   3->5->7->9->10
List2:  8->7
Output: 7
Problem level: Easy"""



import unittest
class ListNode:
   def __init__(self, data, next = None):
      self.data = data
      self.next = next
#ok for all test cases required
class Solution(object):
    def length(self, head):
        count = 0
        while head:
            count+=1
            head = head.next
        return count

    def getIntersectionNode(self, headA, headB):
      #Write Your Code here 
        len1 = self.length(headA)
        len2 = self.length(headB)

        diff = len1 - len2

        if len1 < len2:
            diff = len2 - len1
            headA, headB = headB, headA

        cnt = 0
        while cnt < diff and headA:
            cnt += 1
            headA = headA.next

        while headA and headB:
            if headA.data == headB.data:
                return headA.data
            headA = headA.next
            headB = headB.next
        return -1


headA = ListNode(4)
headA.next = ListNode(7)
headA.next.next = ListNode(9)
headB = ListNode(5)
headB.next = headA.next

ob1 = Solution()
actual = ob1.getIntersectionNode(headA, headB)
expected = 7
print(actual)

headA = ListNode(4)
headB = ListNode(5)
headA.next = ListNode(7)
headA.next.next = ListNode(9)
headB.next = ListNode(17)
headB.next.next = ListNode(18)

ob1 = Solution()
actual = ob1.getIntersectionNode(headA, headB)
expected = -1
print(actual)


