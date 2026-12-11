# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #[1,2,3,4,5]
        #[1,5,2,4,3]
        n = 0
        curr = head
        while curr:
            curr = curr.next
            n += 1

        curr = head
        for i in range(1, n//2):
            # print(curr.val)
            curr = curr.next

        temp = curr.next
        curr.next = None
        curr = temp

        prev = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        # while head:
        #     print(head.val)
        #     head = head.next
        # while prev:
        #     print(prev.val)
        #     prev = prev.next
        #[2,4]
        #[10,8,6]
        while head.next:
            temp1 = head.next
            head.next = prev

            temp2 = prev.next
            prev.next = temp1

            head = temp1
            prev = temp2
        head.next = prev