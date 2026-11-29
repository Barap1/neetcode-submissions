# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        s, f = head, head
        while f and f.next:
            s = s.next
            f = f.next.next
        

        prev = None
        while s:
            np = s.next
            s.next = prev
            prev = s
            s = np
        
        l = head
        r = prev

        while l and r:
            if l.val != r.val:
                return False
            l, r, = l.next, r.next
        
        return True
