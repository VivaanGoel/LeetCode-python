# Definition for singly-linked list.
#class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        x = l1
        y = l2
        l = ListNode()
        curr = l
        carry = 0
        while x or y or carry:
            x_val = x.val if x else 0
            y_val = y.val if y else 0
            a = x_val + y_val + carry
            curr.next = ListNode(a % 10)
            carry = a//10
            if x:
                x = x.next
            if y:
                y = y.next
            curr = curr.next
        return l.next
