# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #1 len of the node as n
        #2 if len and n is same it means we just unlinking the first node so jsut moving the first
        # 3 go all the way until the node stops right before target
        # 4 link the node before target to the node after target removing the nth node from end

        cur = head
        N=0
        while cur is not None:
            cur = cur.next
            N += 1

        if N==n:
            return head.next

        cur = head        
        for _ in range((N-n)-1):
            cur = cur.next
        
        cur.next = cur.next.next
        return head

