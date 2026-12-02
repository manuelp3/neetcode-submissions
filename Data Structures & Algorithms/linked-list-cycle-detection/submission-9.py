# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        if not slow:
            return False
        fast = head.next
        if not fast:
            return False

        while slow and fast.next:
            if slow == fast:
                return True
            slow = slow.next
            fast = fast.next.next
            if not fast:
                return False
        return False