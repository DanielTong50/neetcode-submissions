# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import math
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        result = ListNode()
        curr1 = l1
        curr2 = l2
        curr3 = result
        carry = 0
        while curr1 or curr2:
            val_1 = 0
            val_2 = 0
            if curr1 != None:
                val_1 = curr1.val
            if curr2 != None:
                val_2 = curr2.val
            value = val_1 + val_2 + carry
            final_value = value % 10
            carry = math.floor(value / 10)
            curr3.next = ListNode(final_value)
            if curr1 == None:
                curr1 = None
            else:
                curr1 = curr1.next
            if curr2 == None:
                curr2 = None
            else:
                curr2 = curr2.next
            curr3 = curr3.next
        if carry != 0:
            curr3.next = ListNode(carry)
        return result.next
            