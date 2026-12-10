"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        #1st pass go through the list and map all the og node values as keys for the new node values exact duplicate
        #2nd pass go through the og list again and this time search that in the copies and .get the random and next to link up the stuff properly as now all the future nodes exist in the copies and it will work
        #return the copies.get(head)
        copies = {}
        cur = head
        while cur is not None:
            copies[cur] = Node(cur.val)
            cur = cur.next
        cur = head
        # 2nd pass: connect next and random pointers
        while cur is not None:
            copy = copies[cur]
            copy.next = copies.get(cur.next)
            copy.random = copies.get(cur.random)
            cur = cur.next
        return copies.get(head)