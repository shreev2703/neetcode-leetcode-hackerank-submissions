# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # create a dummy node so we dont lose our first value. Dummy can be used for getting both linked list addition in one pass. create carry variable for carry the places, the linkedlists are in hundreds, tens, ones place automatically. then create a pointer for the dummy node. Then in the while loop while both linkedlist not null and count is not equal zero run it the recursive function. Then run in the recursive function where we check the values in the linkedlist and if not null and if null then value is 0; this way we can account for everything. THen do the math for it where keep the last digit and carry the next one for the next place. the numbers are backward in the linked list as it mentions in the pronblem statement. save this one we keep as a new node in the dummy. Once we did the map we have to move the pointers at l1 and l2 forward if not null. then return the dummy.next so we skip the dummy node and return the actual result.
        dummy = ListNode(0)
        curr = dummy
        carry = 0
        while l1 is not None or l2 is not None or carry != 0:
            if l1 is not None:
                val1 = l1.val
            else:
                val1 = 0
            if l2 is not None:
                val2 = l2.val
            else:
                val2 = 0

            total = val1 + val2 + carry
            carry = total // 10
            digit = total % 10
            curr.next = ListNode(digit)
            curr = curr.next

            if l1 is not None:
                l1 = l1.next
            if l2 is not None:
                l2 = l2.next

        return dummy.next
