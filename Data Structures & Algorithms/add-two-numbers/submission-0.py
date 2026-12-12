# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import math
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        result = ListNode()
        curr3 = result
        carry = 0
        while l1 or l2 or carry != 0:
            val_1 = 0
            val_2 = 0
            if l1 != None:
                val_1 = l1.val
            if l2 != None:
                val_2 = l2.val
            value = val_1 + val_2 + carry
            final_value = value % 10
            carry = math.floor(value / 10)
            curr3.next = ListNode(final_value)
            if l1 == None:
                l2 = None
            else:
                l1 = l1.next
            if l2 == None:
                l2 = None
            else:
                l2 = l2.next
            curr3 = curr3.next
        return result.next
            