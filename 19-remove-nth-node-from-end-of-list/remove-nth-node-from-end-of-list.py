# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        temp = head
        count = 0
        while temp is not None:
            temp = temp.next
            count += 1
        
        position = count - n
        if position == 0:
            return head.next
        temp = head
        skip = 0
        while temp is not None and skip < position-1:
            skip += 1
            temp = temp.next

        temp.next = temp.next.next
        return head

        